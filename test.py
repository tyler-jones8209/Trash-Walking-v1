import gpxpy
import gpxpy.gpx
import folium

# okay so confirmed i can just append a new route onto the same folium map 
# i think i will just turn it into a function that auto generates the addition

gpx_file = open('./test_2.gpx', 'r')

gpx = gpxpy.parse(gpx_file)

points = []

new_gpx_file = open('./test_1.gpx', 'r')

new_gpx = gpxpy.parse(new_gpx_file)

new_points = []

for track in gpx.tracks:
    for segment in track.segments:
        for point in segment.points:
            points.append((point.latitude, point.longitude))

for track in new_gpx.tracks:
    for segment in track.segments:
        for point in segment.points:
            new_points.append((point.latitude, point.longitude))


start_lat, start_lon = points[0]

fol_map = folium.Map(location=[start_lat, start_lon], zoom_start=14)

folium.PolyLine(points, color='red', weight=4, opacity=0.8).add_to(fol_map)
folium.PolyLine(new_points, color='blue', weight=4, opacity=0.8).add_to(fol_map)
# folium.Marker(points[0], popup='Start', icon=folium.Icon(color='white')).add_to(fol_map)
# folium.Marker(points[-1], popup='End', icon=folium.Icon(color='black')).add_to(fol_map)

fol_map.save('gpx_folium_test_map.html')