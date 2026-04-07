
# import folium
# from folium.plugins import HeatMap
# import pandas as pd

# # Define a dictionary of hotspots with coordinates and TRMM FRD values
# hotspots = {
#     # South America
#     "Lake Maracaibo": {"lat": 9.75, "lon": -71.65, "trmm_frd": 232.52},
#     "Cáceres": {"lat": 7.55, "lon": -75.35, "trmm_frd": 172.29},
#     "El Tarra": {"lat": 8.85, "lon": -73.09, "trmm_frd": 138.61},
#     "Norcasia": {"lat": 5.55, "lon": -74.89, "trmm_frd": 124.26},
#     "Majagual": {"lat": 8.54, "lon": -74.62, "trmm_frd": 114.19},
#     "Turbo": {"lat": 8.09, "lon": -76.73, "trmm_frd": 105.28},
#     "Barrancas": {"lat": 11.05, "lon": -72.79, "trmm_frd": 95.38},
#     "Chimoré": {"lat": -17.25, "lon": -65.05, "trmm_frd": 87.96},
#     "El Corozo": {"lat": 10.61, "lon": -71.40, "trmm_frd": 86.01},
#     "Santa Rosa": {"lat": 10.45, "lon": -75.35, "trmm_frd": 77.02},
    
#     # Africa
#     "Kabare": {"lat": -1.85, "lon": 27.75, "trmm_frd": 205.31},
#     "Kampene": {"lat": -3.05, "lon": 27.65, "trmm_frd": 176.71},
#     "Sake": {"lat": -0.95, "lon": 27.95, "trmm_frd": 143.21},
#     "Nguti": {"lat": 5.25, "lon": 9.35, "trmm_frd": 129.58},
#     "Butembo": {"lat": 0.25, "lon": 28.45, "trmm_frd": 129.50},
#     "Boende": {"lat": -0.28, "lon": 20.98, "trmm_frd": 127.52},
#     "Kindu": {"lat": -2.45, "lon": 26.95, "trmm_frd": 117.19},
#     "Baissa": {"lat": 6.95, "lon": 10.45, "trmm_frd": 116.78},
#     "Kisangani": {"lat": 0.35, "lon": 26.65, "trmm_frd": 112.17},

#     # Asia
#     "Daggar": {"lat": 34.45, "lon": 72.35, "trmm_frd": 143.11},
#     "Rājauri": {"lat": 33.38, "lon": 74.55, "trmm_frd": 121.41},
#     "Doāba": {"lat": 33.75, "lon": 70.75, "trmm_frd": 118.81},
#     "Al Ḩadīyah": {"lat": 14.53, "lon": 43.57, "trmm_frd": 108.03},
#     "Murree": {"lat": 33.85, "lon": 73.25, "trmm_frd": 104.59},
#     "Cherrapunji": {"lat": 25.25, "lon": 91.95, "trmm_frd": 101.79},
#     "Paka": {"lat": 4.75, "lon": 103.05, "trmm_frd": 97.02},
#     "Kota Tinggi": {"lat": 1.95, "lon": 103.85, "trmm_frd": 95.92},
#     "Tenggulun": {"lat": 3.75, "lon": 98.05, "trmm_frd": 94.64},
#     "Kuala Lumpur": {"lat": 3.15, "lon": 101.65, "trmm_frd": 93.96},
    
#     # North America
#     "Patulul": {"lat": 14.35, "lon": -91.15, "trmm_frd": 116.76},
#     "Catarina": {"lat": 14.85, "lon": -92.05, "trmm_frd": 103.23},
#     "San Luis": {"lat": 22.35, "lon": -83.95, "trmm_frd": 100.63},
#     "Chambellan": {"lat": 18.55, "lon": -74.35, "trmm_frd": 100.24},
#     "San Jerónimo": {"lat": 13.15, "lon": -87.25, "trmm_frd": 99.39},
#     "Rodas": {"lat": 22.35, "lon": -80.56, "trmm_frd": 98.22},
#     "Venezuela": {"lat": 21.75, "lon": -78.85, "trmm_frd": 98.06},
#     "Mañalich": {"lat": 22.85, "lon": -82.15, "trmm_frd": 95.32},
#     "Rosamorada": {"lat": 22.15, "lon": -105.25, "trmm_frd": 86.96},
#     "Balaclava": {"lat": 18.15, "lon": -77.65, "trmm_frd": 85.78},
    
#     # Oceania
#     "Derby": {"lat": -15.35, "lon": 125.35, "trmm_frd": 92.15},
#     "Kununurra": {"lat": -14.45, "lon": 126.55, "trmm_frd": 86.75},
#     "Ambunti": {"lat": -4.75, "lon": 142.95, "trmm_frd": 59.69},
#     "McMinns Lagoon": {"lat": -12.55, "lon": 131.15, "trmm_frd": 57.13},
#     "Darwin": {"lat": -12.46, "lon": 130.84, "trmm_frd": 55.57},
#     "Mount Isa": {"lat": -19.15, "lon": 137.85, "trmm_frd": 51.35},
#     "Halls Creek": {"lat": -17.45, "lon": 126.05, "trmm_frd": 51.22},
# }

# # Initialize map
# m = folium.Map(location=[0, 0], zoom_start=2)

# # HeatMap layer for TRMM data (1998-2016)
# heat_data_trmm = [[info['lat'], info['lon'], info['trmm_frd']] for hotspot, info in hotspots.items()]
# HeatMap(heat_data_trmm, name="TRMM (1998-2016)", radius=8, max_zoom=1, blur=6, min_opacity=0.2, gradient={0.4: 'blue', 0.65: 'lime', 1: 'red'}).add_to(m)

# # Load the ISS data to calculate FRD for the ISS layer
# iss_data_path = '/home/jafar/Desktop/Data_science_computer_lab/My_project2/lightning_data_processed_with_timestamps.csv'  # update this path
# iss_df = pd.read_csv(iss_data_path, parse_dates=['timestamp'])

# # Function to calculate FRD
# def calculate_frd(data, lat, lon, radius_km=50):
#     # filter data around the hotspot within the specified radius
#     hotspot_data = data[((data['latitude'] - lat)**2 + (data['longitude'] - lon)**2)**0.5 <= radius_km]
#     if hotspot_data.empty:
#         return 0  # No data within the radius, return FRD as 0
#     total_flashes = hotspot_data.shape[0]
#     area_km2 = 3.14159 * (radius_km ** 2)
#     frd_per_year = total_flashes / area_km2 / len(hotspot_data['timestamp'].dt.year.unique())
#     return frd_per_year

# # HeatMap layer for ISS data (2017-2023)
# heat_data_iss = [[info['lat'], info['lon'], calculate_frd(iss_df, info['lat'], info['lon'])] for hotspot, info in hotspots.items()]
# HeatMap(heat_data_iss, name="ISS (2017-2023)", radius=8, max_zoom=1, blur=6, min_opacity=0.2, gradient={0.4: 'blue', 0.65: 'lime', 1: 'red'}).add_to(m)

# # Add layer control
# folium.LayerControl().add_to(m)

# # Save to an HTML file
# m.save("Interactive_map.html")
# print("Interactive map created and saved.")




# This code makes Interactive map

import pandas as pd
import folium
from folium.plugins import HeatMap
from folium import LayerControl
from tqdm import tqdm

# Path to your lightning data CSV file
data_path = "C:/Users/Totu-vostro-5640/Desktop/togrul/Jafar/Jafar/new_lightning_data_processed_with_timestamps/new_lightning_data_processed_with_timestamps.csv"

# Load the data and limit columns to save memory
try:
    data = pd.read_csv(data_path, usecols=['latitude', 'longitude', 'timestamp'], parse_dates=['timestamp'])
    print(f"Data loaded successfully. Total records: {len(data)}")
except Exception as e:
    print(f"Error loading data: {e}")
    exit()

# Define the three locations of interest
locations_of_interest = [
    {"name": "Lake Maracaibo", "lat": 9.75, "lon": -71.65},
    {"name": "Chimoré", "lat": -17.25, "lon": -65.05},
    {"name": "Kisangani", "lat": 0.35, "lon": 26.65},
     {"name": "Kabare", "lat": -1.85, "lon": 27.75, "trmm_frd": 205.31},
    {"name": "Kampene", "lat": -3.05, "lon": 27.65, "trmm_frd": 176.71},
    {"name": "Sake", "lat": -0.95, "lon": 27.95, "trmm_frd": 143.21},
    {"name": "Nguti", "lat": 5.25, "lon": 9.35, "trmm_frd": 129.58},
    {"name": "Butembo", "lat": 0.25, "lon": 28.45, "trmm_frd": 129.50},
    {"name": "Boende", "lat": -0.28, "lon": 20.98, "trmm_frd": 127.52},
    {"name": "Kindu", "lat": -2.45, "lon": 26.95, "trmm_frd": 117.19},
    {"name": "Baissa", "lat": 6.95, "lon": 10.45, "trmm_frd": 116.78},
    {"name": "Kisangani", "lat": 0.35, "lon": 26.65, "trmm_frd": 112.17},
    
]

# Extract year from the timestamp column
data['year'] = data['timestamp'].dt.year

# Filter the dataset for the years of interest (2017–2023)
filtered_data = data[data['year'].between(2017, 2023)]

# Further filter the dataset for the locations of interest
filtered_data['lat_rounded'] = filtered_data['latitude'].round(2)
filtered_data['lon_rounded'] = filtered_data['longitude'].round(2)

location_conditions = [
    (filtered_data['lat_rounded'] == loc['lat']) & (filtered_data['lon_rounded'] == loc['lon'])
    for loc in locations_of_interest
]

# Combine all location filters using logical OR
combined_condition = location_conditions[0]
for condition in location_conditions[1:]:
    combined_condition |= condition

filtered_data = filtered_data[combined_condition]

print(f"Filtered data for selected locations and years. Remaining records: {len(filtered_data)}")

# Initialize a map centered globally
m = folium.Map(location=[0, 0], zoom_start=2)

# Group by year and add heatmaps
for year, group in tqdm(filtered_data.groupby('year'), desc="Processing years"):
    print(f"Processing year {year}, records: {len(group)}")
    heat_data = group[['latitude', 'longitude']].dropna().values.tolist()
    if heat_data:
        HeatMap(
            heat_data,
            name=f"Lightning Hotspots {year}",
            radius=8,
            max_zoom=1,
            blur=6,
            min_opacity=0.4,
        ).add_to(m)

# Add markers for the three locations
for location in locations_of_interest:
    folium.Marker(
        [location['lat'], location['lon']],
        popup=f"{location['name']}",
        tooltip=location['name'],
        icon=folium.Icon(color="red"),
    ).add_to(m)

# Add a layer control to toggle between years
LayerControl().add_to(m)

# Save the map to an HTML file
output_path = "C:/Users/Totu-vostro-5640/Desktop/togrul/Jafar/Jafar/interactive_hotspots_map.html"
m.save(output_path)

print(f"Interactive map created and saved to: {output_path}")
