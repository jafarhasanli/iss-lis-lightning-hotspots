import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point

# Load and preprocess data
data_file = "/home/jafar/Desktop/Data_science_computer_lab/My_project2/new_lightning_data_processed_with_timestamps.csv"
df = pd.read_csv(data_file)

# Ensure timestamps are in datetime format
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Extract year, month, and season information
df['year'] = df['timestamp'].dt.year
df['month'] = df['timestamp'].dt.month
df['season'] = df['timestamp'].dt.month % 12 // 3 + 1  # Spring = 1, Summer = 2, Fall = 3, Winter = 4

### 1. Monthly Analysis ###
monthly_counts = df.groupby(['year', 'month']).size().unstack(level=0)
plt.figure(figsize=(14, 8))
monthly_counts.plot(title="Monthly Lightning Event Counts (Seasonality)")
plt.xlabel("Month")
plt.ylabel("Number of Lightning Events")
plt.legend(title="Year")
plt.show()

### 2. Seasonal Analysis ###
# Define a dictionary for season names
season_labels = {1: "Spring", 2: "Summer", 3: "Fall", 4: "Winter"}
df['season_name'] = df['season'].map(season_labels)

seasonal_counts = df.groupby(['year', 'season_name']).size().unstack(level=0)
plt.figure(figsize=(12, 8))
seasonal_counts.plot(kind="bar", title="Seasonal Lightning Event Counts")
plt.xlabel("Season")
plt.ylabel("Number of Lightning Events")
plt.legend(title="Year")
plt.show()

### 3. Yearly Analysis ###
yearly_counts = df.groupby('year').size()
plt.figure(figsize=(10, 6))
yearly_counts.plot(kind="bar", color="skyblue", title="Yearly Lightning Event Counts")
plt.xlabel("Year")
plt.ylabel("Number of Lightning Events")
plt.show()

### 4. Lightning Hotspot Map ###
# Binning lat/lon for geographic analysis
lat_bins = range(-90, 91, 1)
lon_bins = range(-180, 181, 1)
df['lat_bin'] = pd.cut(df['latitude'], bins=lat_bins, labels=lat_bins[:-1])
df['lon_bin'] = pd.cut(df['longitude'], bins=lon_bins, labels=lon_bins[:-1])

# Aggregate data by geographic bins
hotspot_df = df.groupby(['lat_bin', 'lon_bin']).size().reset_index(name='Flash Count')
significant_hotspots = hotspot_df[hotspot_df['Flash Count'] > 0]  # Filter for non-zero hotspots

# Convert lat/lon to geometric points for mapping
significant_hotspots['lat_bin'] = significant_hotspots['lat_bin'].astype(float)
significant_hotspots['lon_bin'] = significant_hotspots['lon_bin'].astype(float)
significant_hotspots['geometry'] = significant_hotspots.apply(lambda row: Point(row['lon_bin'], row['lat_bin']), axis=1)
gdf = gpd.GeoDataFrame(significant_hotspots, geometry='geometry')

# Plotting lightning hotspots on a world map
world = gpd.read_file("/home/jafar/Desktop/Data_science_computer_lab/naturalearth/ne_110m_admin_0_countries/ne_110m_admin_0_countries.shp")
fig, ax = plt.subplots(figsize=(15, 10))
world.plot(ax=ax, color="lightgray")

# Plot hotspots with flash counts
gdf.plot(ax=ax, marker="o", color="red", markersize=5, alpha=0.5, label="Hotspot")
plt.title("Geographic Distribution of Lightning Hotspots")
plt.legend()
plt.show()
