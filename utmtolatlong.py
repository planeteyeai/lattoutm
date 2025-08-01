import pandas as pd
import pyproj

# Function to convert UTM to Lat/Lon
def utm_to_latlon(easting, northing, zone, hemisphere='N'):
    # Define the UTM projection and WGS84 projection
    if hemisphere.upper() == 'N':
        proj = pyproj.Proj(proj='utm', zone=zone, datum='WGS84', ellps='WGS84', northern=True)
    else:
        proj = pyproj.Proj(proj='utm', zone=zone, datum='WGS84', ellps='WGS84', northern=False)
    
    # Convert UTM to Latitude and Longitude
    lon, lat = proj(easting, northing, inverse=True)
    return lat, lon

# Read CSV file 
df = pd.read_csv('NANDED_RL_DATA.csv')

# Define your UTM zone and hemisphere (assuming zone 33N for this example)
utm_zone = 43  # Replace with your actual UTM zone number
hemisphere = 'N'  # Change to 'S' if in the Southern Hemisphere

# Create new columns for Latitude and Longitude
df['Latitude'], df['Longitude'] = zip(*df.apply(lambda row: utm_to_latlon(row['EASTING'], row['NORTHING'], utm_zone, hemisphere), axis=1))

# Save the updated data to a new CSV file
df.to_csv('converted_coordinates.csv', index=False)

# Print the first few rows of the converted data
print(df.head())
