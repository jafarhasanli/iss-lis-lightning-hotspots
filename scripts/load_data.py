# This code converts data to csv file

import os
import re
import h5py
import pandas as pd
from netCDF4 import Dataset

def extract_timestamp(filename):
    """Extract the date from filename and format it as a timestamp."""
    date_str = re.search(r'(\d{8})', filename)
    if date_str:
        date_str = date_str.group(1)
        return f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:]}"
    return None

def data_generator(directory):
    """Yield data records one by one from each file in the directory."""
    for filename in os.listdir(directory):
        if filename.endswith(".nc") or filename.endswith(".hdf"):
            timestamp = extract_timestamp(filename)
            file_path = os.path.join(directory, filename)

            try:
                if filename.endswith(".nc"):
                    with Dataset(file_path, "r") as nc_file:
                        latitudes = nc_file.variables['lightning_event_lat'][:]
                        longitudes = nc_file.variables['lightning_event_lon'][:]
                        amplitudes = nc_file.variables['lightning_event_amplitude'][:]
                        
                elif filename.endswith(".hdf"):
                    with h5py.File(file_path, "r") as hdf_file:
                        latitudes = hdf_file['lightning_event_lat'][:]
                        longitudes = hdf_file['lightning_event_lon'][:]
                        amplitudes = hdf_file['lightning_event_amplitude'][:]

                for lat, lon, amp in zip(latitudes, longitudes, amplitudes):
                    yield {'latitude': lat, 'longitude': lon, 'amplitude': amp, 'timestamp': timestamp}

            except Exception as e:
                print(f"Error reading file {filename}: {e}")

def load_data_with_timestamps(directory, output_file):
    """Process files and write data in chunks to avoid memory overload."""
    batch_size = 1000
    batch_data = []

    for record in data_generator(directory):
        batch_data.append(record)
        if len(batch_data) >= batch_size:
            # Append to CSV file
            pd.DataFrame(batch_data).to_csv(output_file, mode='a', header=not os.path.exists(output_file), index=False)
            batch_data = []

    # Write any remaining data
    if batch_data:
        pd.DataFrame(batch_data).to_csv(output_file, mode='a', header=not os.path.exists(output_file), index=False)

    print(f"Data saved successfully to {output_file}")

# Example usage
if __name__ == "__main__":
    directory = "/home/jafar/Desktop/Data_science_computer_lab/earth_2023"
    output_file = "/home/jafar/Desktop/Data_science_computer_lab/My_project2/lightning_data_with_timestamps_2023.csv"
    load_data_with_timestamps(directory, output_file)
