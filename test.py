import gpxpy
import folium
from folium.plugins import MousePosition
import argparse
import os
from dotenv import load_dotenv

def create_folium_map(start_lat, start_lon, start_zoom=15.5):

    fol_map = folium.Map(location=[start_lat, start_lon], zoom_start=start_zoom)

    return fol_map


def parse_gpx_points(file_path, bounds=None):

    gpx_file = open(file_path)

    gpx = gpxpy.parse(gpx_file)

    points = []

    for track in gpx.tracks:
        for segment in track.segments:
            for point in segment.points:
                coord = (point.latitude, point.longitude)
                if bounds[0][0] < coord[0] < bounds[1][0] and bounds[0][1] < coord[1] < bounds[1][1]:
                    continue
                else:
                    points.append(coord) 

    return points


def add_gps_route_to_map(fol_map, points, color="red", weight=4, opacity=0.8, popup=None):
 
    folium.PolyLine(points, color=color, weight=weight, opacity=opacity, popup=str(popup)).add_to(fol_map)
    

def main():

    load_dotenv()

    parser = argparse.ArgumentParser(description="parsin args n shid")
    parser.add_argument("-f", "--file", help="path to input GPX file")
    parser.add_argument("-d", "--directory", help="path to directory containing multiple GPX files")
    args = parser.parse_args()

    bounds = []

    bottom_left = os.getenv("BOTTOM_LEFT")
    bottom_left = tuple(map(float, bottom_left.split(",")))
    bounds.append(bottom_left)

    top_right = os.getenv("TOP_RIGHT")
    top_right = tuple(map(float, top_right.split(",")))
    bounds.append(top_right)

    fol_map = create_folium_map(start_lat=os.getenv("START_LAT"), start_lon=os.getenv("START_LON"))

    hue, sat, light = 250, 100, 85

    with os.scandir(str(args.directory)) as gpx_files:
        for file in gpx_files:
            if file.is_file():
                popup = file.name
                if "-" in popup:
                    popup = popup.split('-')
                    popup = popup[:-1]
                    popup[0] = popup[0].replace('.', '').replace('\\', '')
                    popup = "/".join(popup)
                else:
                    popup = file.name

                points = parse_gpx_points(f"{args.directory}{file.name}", bounds=bounds)

                line_color = f"hsl({hue}, {sat}%, {light}%)"
                add_gps_route_to_map(fol_map, points=points, color=line_color, weight=6, opacity=0.9, popup=popup)

                light -= 5

    MousePosition().add_to(fol_map)

    fol_map.save('gpx_folium_test_map.html')

main()
