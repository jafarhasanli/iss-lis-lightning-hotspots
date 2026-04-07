# Visualize the Most Active Hotspots

import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from shapely.geometry import Point

# Load the hotspot data
hotspot_data_file = "/home/jafar/Desktop/Data_science_computer_lab/My_project2/recalculated_hotspot_frequency.csv"
hotspot_df = pd.read_csv(hotspot_data_file)

# Step 1: Filter the top N hotspots by flash count
top_n = 100  # Adjust this value to display more or fewer hotspots
top_hotspots = hotspot_df.nlargest(top_n, 'Flash Count')

# Step 2: Create geometry points for geographic plotting
top_hotspots['geometry'] = top_hotspots.apply(lambda row: Point(float(row['lon_bin']), float(row['lat_bin'])), axis=1)
gdf = gpd.GeoDataFrame(top_hotspots, geometry='geometry')

# Step 3: Plot the world map with only the most active hotspots
world = gpd.read_file("/home/jafar/Desktop/naturalearth/ne_110m_admin_0_countries/ne_110m_admin_0_countries.shp")

fig, ax = plt.subplots(figsize=(15, 10))
world.plot(ax=ax, color="lightgrey")

# Plot the most popular hotspots on the map
gdf.plot(ax=ax, marker="o", color="red", markersize=5, alpha=0.7, label="Top Lightning Hotspot")
plt.legend()
plt.title(f"Top {top_n} Geographic Lightning Hotspots")
plt.show()


