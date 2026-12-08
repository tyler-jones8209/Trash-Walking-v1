import gpxpy
import folium
from folium.plugins import MousePosition
import argparse
import os
import sys
from dotenv import load_dotenv

# create the folium map object or class or whatever
# starting lat, lon, and zoom as parameters
def create_folium_map(start_lat, start_lon, start_zoom=15.5):

    fol_map = folium.Map(location=[start_lat, start_lon], zoom_start=start_zoom)

    return fol_map

# parse gpx file and grab each point latitude and longitude and return a list of tuples
# bounds parameter to exclude an area of points: [(bottom_left_lat, bottom_left_lon), (top_right_lat, top_right_lon)]
# ^^ currently only accepts one pair of tuples (one excluded area)
def parse_gpx_points(file_path, bounds=None):

    # open and parse GPX file
    try:
        gpx_file = open(file_path)
        gpx = gpxpy.parse(gpx_file)

    except FileNotFoundError:
        print(f"Error: {file_path} not found")
        sys.exit(1)

    points = []

    # grab points from each segment of each track
    for track in gpx.tracks:
        for segment in track.segments:
            for point in segment.points:

                # append coord to points list if coord is not within exclusion area
                coord = (point.latitude, point.longitude)
                if bounds[0][0] < coord[0] < bounds[1][0] and bounds[0][1] < coord[1] < bounds[1][1]:
                    continue
                else:
                    points.append(coord) 

    return points


# append GPS route from parsed points with some extra parameters
def add_gps_route_to_map(fol_map, points, color="red", weight=4, opacity=0.8, popup=None):
 
    folium.PolyLine(points, color=color, weight=weight, opacity=opacity, popup=str(popup)).add_to(fol_map)


def main():

    # parse .env file and load variables
    load_dotenv()

    # command line arg parser
    parser = argparse.ArgumentParser(description="parsin args n shid")
    parser.add_argument("-f", "--file", help="path to input GPX file")
    parser.add_argument("-d", "--directory", help="path to directory containing multiple GPX files")
    args = parser.parse_args()

    # create bounds from .env file variables
    bounds = []

    bottom_left = os.getenv("BOTTOM_LEFT")
    bottom_left = tuple(map(float, bottom_left.split(",")))
    bounds.append(bottom_left)

    top_right = os.getenv("TOP_RIGHT")
    top_right = tuple(map(float, top_right.split(",")))
    bounds.append(top_right)

    # create folium map with starting lat and lon from .env file
    fol_map = create_folium_map(start_lat=os.getenv("START_LAT"), start_lon=os.getenv("START_LON"))

    # HSL color format for route lines
    # i picked this because it was a color format that i could continously change one variable (light) and get desierable results
    hue, sat, light = 250, 100, 85

    # scan input dir for GPX giles
    with os.scandir(str(args.directory)) as gpx_files:
        for file in gpx_files:
            if file.is_file():

                # popup name is just the stripped file name
                # GPX Tracker auto creates file names with date so it's convenient (e.g., 01-Dec-2026-1234.gpx)
                popup = file.name
                if "-" in popup:
                    popup = popup.split('-')
                    popup = popup[:-1]
                    popup[0] = popup[0].replace('.', '').replace('\\', '')
                    popup = "/".join(popup)

                # default to whatever the filename is
                else:
                    popup = file.name

                # parse points from GPX file
                points = parse_gpx_points(f"{args.directory}{file.name}", bounds=bounds)

                line_color = f"hsl({hue}, {sat}%, {light}%)"
                add_gps_route_to_map(fol_map, points=points, color=line_color, weight=6, opacity=0.9, popup=popup)

                # decreasing this var makes it to where the most recent run has the most color and is most identifiable
                # ^^ older routes appear less and less bright/colorful which encourages re-running to keep up on trash collection
                # works fine for a few runs but any more than 5 will likely require a dynamic solution
                light -= 5

    # show current mouse position
    MousePosition().add_to(fol_map)

    # save and create HTML map
    fol_map.save('gpx_folium_test_map.html')

main()
