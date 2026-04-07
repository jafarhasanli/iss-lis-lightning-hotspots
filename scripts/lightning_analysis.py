# recalculate_hotspots
# validate_processed_data
#  conduct_data_analysis

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point

# Load data
data_file = "/home/jafar/Desktop/Data_science_computer_lab/My_project2/lightning_data_processed_with_timestamps.csv"
df = pd.read_csv(data_file)

# Task 1: Recalculate Hotspot Frequencies and Flash Density
def recalculate_hotspot_frequencies(df):
    lat_bins = np.arange(-90, 91, 1)
    lon_bins = np.arange(-180, 181, 1)
    df['lat_bin'] = pd.cut(df['latitude'], bins=lat_bins, labels=lat_bins[:-1])
    df['lon_bin'] = pd.cut(df['longitude'], bins=lon_bins, labels=lon_bins[:-1])
    hotspot_freq = df.groupby(['lat_bin', 'lon_bin']).size().reset_index(name='Flash Count')
    hotspot_freq = hotspot_freq[hotspot_freq['Flash Count'] > 0]
    hotspot_freq.to_csv("/home/jafar/Desktop/Data_science_computer_lab/My_project2/recalculated_hotspot_frequency.csv", index=False)
    print("Hotspot frequencies recalculated and saved.")

# Task 2: Validate Processed Data
def validate_processed_data(df):
    missing_data = df.isnull().sum()
    print("Missing Data:\n", missing_data)
    print("\nBasic Statistics:")
    print(df.describe())
    unique_timestamps = df['timestamp'].nunique()
    print(f"\nTotal unique timestamps: {unique_timestamps}")


# Main Execution Block
if __name__ == "__main__":
    recalculate_hotspot_frequencies(df)
    validate_processed_data(df)
  
