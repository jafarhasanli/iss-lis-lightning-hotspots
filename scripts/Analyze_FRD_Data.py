import pandas as pd
import matplotlib.pyplot as plt

# Load the ISS data (2017–2023) containing latitude, longitude, and timestamp
iss_data_path = '/home/jafar/Desktop/Data_science_computer_lab/My_project2/new_lightning_data_processed_with_timestamps.csv'
iss_df = pd.read_csv(iss_data_path, parse_dates=['timestamp'])

# Define a dictionary of hotspots with TRMM FRD values (1998–2013)
hotspots = {
    # South America
    "Lake Maracaibo": {"lat": 9.75, "lon": -71.65, "trmm_frd": 232.52},
    "Cáceres": {"lat": 7.55, "lon": -75.35, "trmm_frd": 172.29},
    "El Tarra": {"lat": 8.85, "lon": -73.09, "trmm_frd": 138.61},
    "Norcasia": {"lat": 5.55, "lon": -74.89, "trmm_frd": 124.26},
    "Majagual": {"lat": 8.54, "lon": -74.62, "trmm_frd": 114.19},
    "Turbo": {"lat": 8.09, "lon": -76.73, "trmm_frd": 105.28},
    "Barrancas": {"lat": 11.05, "lon": -72.79, "trmm_frd": 95.38},
    "Chimoré": {"lat": -17.25, "lon": -65.05, "trmm_frd": 87.96},
    "El Corozo": {"lat": 10.61, "lon": -71.40, "trmm_frd": 86.01},
    "Santa Rosa": {"lat": 10.45, "lon": -75.35, "trmm_frd": 77.02},
    
    # Africa
    "Kabare": {"lat": -1.85, "lon": 27.75, "trmm_frd": 205.31},
    "Kampene": {"lat": -3.05, "lon": 27.65, "trmm_frd": 176.71},
    "Sake": {"lat": -0.95, "lon": 27.95, "trmm_frd": 143.21},
    "Nguti": {"lat": 5.25, "lon": 9.35, "trmm_frd": 129.58},
    "Butembo": {"lat": 0.25, "lon": 28.45, "trmm_frd": 129.50},
    "Boende": {"lat": -0.28, "lon": 20.98, "trmm_frd": 127.52},
    "Kindu": {"lat": -2.45, "lon": 26.95, "trmm_frd": 117.19},
    "Baissa": {"lat": 6.95, "lon": 10.45, "trmm_frd": 116.78},
    "Kisangani": {"lat": 0.35, "lon": 26.65, "trmm_frd": 112.17},

    # Asia
    "Daggar": {"lat": 34.45, "lon": 72.35, "trmm_frd": 143.11},
    "Rājauri": {"lat": 33.38, "lon": 74.55, "trmm_frd": 121.41},
    "Doāba": {"lat": 33.75, "lon": 70.75, "trmm_frd": 118.81},
    "Al Ḩadīyah": {"lat": 14.53, "lon": 43.57, "trmm_frd": 108.03},
    "Murree": {"lat": 33.85, "lon": 73.25, "trmm_frd": 104.59},
    "Cherrapunji": {"lat": 25.25, "lon": 91.95, "trmm_frd": 101.79},
    "Paka": {"lat": 4.75, "lon": 103.05, "trmm_frd": 97.02},
    "Kota Tinggi": {"lat": 1.95, "lon": 103.85, "trmm_frd": 95.92},
    "Tenggulun": {"lat": 3.75, "lon": 98.05, "trmm_frd": 94.64},
    "Kuala Lumpur": {"lat": 3.15, "lon": 101.65, "trmm_frd": 93.96},
    
    # North America
    "Patulul": {"lat": 14.35, "lon": -91.15, "trmm_frd": 116.76},
    "Catarina": {"lat": 14.85, "lon": -92.05, "trmm_frd": 103.23},
    "San Luis": {"lat": 22.35, "lon": -83.95, "trmm_frd": 100.63},
    "Chambellan": {"lat": 18.55, "lon": -74.35, "trmm_frd": 100.24},
    "San Jerónimo": {"lat": 13.15, "lon": -87.25, "trmm_frd": 99.39},
    "Rodas": {"lat": 22.35, "lon": -80.56, "trmm_frd": 98.22},
    "Venezuela": {"lat": 21.75, "lon": -78.85, "trmm_frd": 98.06},
    "Mañalich": {"lat": 22.85, "lon": -82.15, "trmm_frd": 95.32},
    "Rosamorada": {"lat": 22.15, "lon": -105.25, "trmm_frd": 86.96},
    "Balaclava": {"lat": 18.15, "lon": -77.65, "trmm_frd": 85.78},
    
    # Oceania
    "Derby": {"lat": -15.35, "lon": 125.35, "trmm_frd": 92.15},
    "Kununurra": {"lat": -14.45, "lon": 126.55, "trmm_frd": 86.75},
    "Ambunti": {"lat": -4.75, "lon": 142.95, "trmm_frd": 59.69},
    "McMinns Lagoon": {"lat": -12.55, "lon": 131.15, "trmm_frd": 57.13},
    "Darwin": {"lat": -12.46, "lon": 130.84, "trmm_frd": 55.57},
    "Mount Isa": {"lat": -19.15, "lon": 137.85, "trmm_frd": 51.35},
    "Halls Creek": {"lat": -17.45, "lon": 126.05, "trmm_frd": 51.22},
}

# Function to calculate FRD (flashes per km² per year) around a hotspot
def calculate_frd(data, lat, lon, radius_km=50):
    # Filter data around the hotspot within the specified radius
    hotspot_data = data[((data['latitude'] - lat)**2 + (data['longitude'] - lon)**2)**0.5 <= radius_km]
    
    if hotspot_data.empty:
        return 0  # No data within the radius, return FRD as 0
    
    # Calculate total flashes per year and divide by area in km² to get FRD
    total_flashes = hotspot_data.shape[0]
    area_km2 = 3.14159 * (radius_km ** 2)
    frd_per_year = total_flashes / area_km2 / len(hotspot_data['timestamp'].dt.year.unique())
    return frd_per_year

# Calculate FRD for each hotspot using ISS data (2017–2023)
iss_frd_results = []
for hotspot, info in hotspots.items():
    frd = calculate_frd(iss_df, info['lat'], info['lon'])
    iss_frd_results.append({"Hotspot": hotspot, "ISS_FRD": frd, "TRMM_FRD": info["trmm_frd"]})

# Convert results to a DataFrame
frd_comparison_df = pd.DataFrame(iss_frd_results)

# Display the DataFrame
print(frd_comparison_df)

# Create a column chart for comparison
plt.figure(figsize=(14, 8))
x = frd_comparison_df['Hotspot']

# Bar width
bar_width = 0.4

# Positions of bars on x-axis
r1 = range(len(frd_comparison_df))
r2 = [x + bar_width for x in r1]

# Plot the data
plt.bar(r1, frd_comparison_df['ISS_FRD'], color='blue', width=bar_width, label='ISS FRD (2017-2023)')
plt.bar(r2, frd_comparison_df['TRMM_FRD'], color='orange', width=bar_width, label='TRMM FRD (1998-2013)')

# Add labels, title, and legend
plt.xlabel('Hotspot', fontsize=14)
plt.ylabel('FRD (flashes/km²/year)', fontsize=14)
plt.title('Comparison of FRD (ISS 2017-2023 vs TRMM 1998-2013)', fontsize=16)
plt.xticks([r + bar_width/2 for r in range(len(frd_comparison_df))], x, rotation=90)
plt.legend()

# Adjust layout and show plot
plt.tight_layout()
plt.show()
