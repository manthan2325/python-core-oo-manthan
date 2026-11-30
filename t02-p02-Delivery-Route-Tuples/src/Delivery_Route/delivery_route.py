
coordinates = [
    (13.08, 80.27),
    (13.00, 80.20),
    (12.97, 80.22)
]

start = coordinates[0]
end = coordinates[-1]

latitudes = [lat for lat, lon in coordinates]
longitudes = [lon for lat,lon in coordinates]

bounding_box = (min(latitudes), max(latitudes), min(longitudes), max(longitudes))

print("Start:", start)
print("End:", end)
print("Bounding Box:", bounding_box)

try:
    coordinates[0][0] = 15.0
except TypeError as e:
    print("Error:", e)


