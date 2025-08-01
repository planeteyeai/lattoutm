import pandas as pd
import pyproj
import os

# Function to convert Latitude and Longitude to UTM Zone 43N
def latlon_to_utm(lat, lon):
    proj = pyproj.Proj(proj='utm', zone=43, datum='WGS84', ellps='WGS84', northern=True)
    easting, northing = proj(lon, lat)
    return easting, northing

# Input filename
input_file = 'median_lat_long_with_chainage.xlsx'

# Generate output filename by appending '_converted' before the extension
base, ext = os.path.splitext(input_file)
output_file = f"{base}_converted{ext}"

# Read input CSV
df = pd.read_excel(input_file)

# Convert Lat/Lon to UTM
df['EASTING'], df['NORTHING'] = zip(*df.apply(lambda row: latlon_to_utm(row['latitude'], row['longitude']), axis=1))

# Save the converted data
df.to_excel(output_file, index=False)

# Confirm output
print(f"Converted file saved as: {output_file}")
print(df.head())
