import gpxpy
import folium
import argparse
import os
from dotenv import load_dotenv

def create_folium_map(start_lat, start_lon, start_zoom=15.5):

    fol_map = folium.Map(location=[start_lat, start_lon], zoom_start=start_zoom)

    return fol_map

def parse_gpx_points(file_path):

    gpx_file = open(file_path)

    gpx = gpxpy.parse(gpx_file)

    points = []

    for track in gpx.tracks:
        for segment in track.segments:
            for point in segment.points:
                points.append((point.latitude, point.longitude))

    return points


def add_gps_route_to_map(fol_map, points, color="red", weight=4, opacity=0.8, popup=None):
 
    folium.PolyLine(points, color=color, weight=weight, opacity=opacity, popup=str(popup)).add_to(fol_map)

    
def main():

    load_dotenv()

    parser = argparse.ArgumentParser(description="parsin args n shid")
    parser.add_argument("-f", "--file", help="path to input GPX file")
    parser.add_argument("-d", "--directory", help="path to directory containing multiple GPX files")
    args = parser.parse_args()

    fol_map = create_folium_map(start_lat=os.getenv("LAT"), start_lon=os.getenv("LON"))

    hue, sat, light = 230, 100, 85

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

                points = parse_gpx_points(f"{args.directory}{file.name}")

                line_color = f"hsl({hue}, {sat}%, {light}%)"
                add_gps_route_to_map(fol_map, points=points, color=line_color, weight=6, opacity=0.9, popup=popup)

                light -= 5

    fol_map.save('gpx_folium_test_map.html')

main()
