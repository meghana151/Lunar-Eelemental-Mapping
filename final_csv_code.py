from astropy.io import fits
import os
import pandas as pd
from datetime import datetime, timedelta
from sunpy.net import Fido
from sunpy.net import attrs as a
from tqdm import tqdm
import ephem

# Common folder and output file
common_parent_folder = "/home/niweshsah/Desktop/ISRO_high_prep/march_fits_data/cla/cla/data/calibrated/2021/03"
output_csv = 'new_CLASS_data.csv'

# Define event type
event_type = "FL"

# Set the number of files to process (set to None for all files)
n = 10  # Example: process all files. Set to an integer for a specific number of files.

# Function to fetch solar flare data
def solarFlare(tstart, tend):
    result = Fido.search(
        a.Time(tstart, tend),
        a.hek.EventType(event_type),
        a.hek.OBS.Observatory == "GOES"
    )
    
    hek_results = result["hek"]
    available_columns = hek_results.colnames
    required_columns = ["event_starttime", "event_peaktime", "fl_goescls"]

    if not set(required_columns).issubset(set(available_columns)):
        print(f"Missing columns in HEK data: {set(required_columns) - set(available_columns)}")
        return pd.DataFrame()

    filtered_results = hek_results["event_starttime", "event_peaktime", "fl_goescls"]
    flare_data = filtered_results.to_pandas()

    def goes_class_to_value(goes_class):
        if pd.isna(goes_class):
            return None
        if goes_class.startswith('M'):
            return float(goes_class[1:]) * 1e-5
        elif goes_class.startswith('X'):
            return float(goes_class[1:]) * 1e-4
        elif goes_class.startswith('C'):
            return float(goes_class[1:]) * 1e-6
        elif goes_class.startswith('B'):
            return float(goes_class[1:]) * 1e-7
        elif goes_class.startswith('A'):
            return float(goes_class[1:]) * 1e-8
        return None

    flare_data['intensity'] = flare_data['fl_goescls'].apply(goes_class_to_value)
    flare_data['event_peaktime'] = pd.to_datetime(flare_data['event_peaktime'], errors='coerce')
    return flare_data

# Function to get all full moon dates within a specific date range
def get_full_moon_dates_within_range(start_date, end_date):
    start_date = datetime.strptime(start_date, '%Y-%m-%d')
    end_date = datetime.strptime(end_date, '%Y-%m-%d')
    current_date = start_date
    full_moon_dates_within_range = []

    while current_date <= end_date:
        full_moon = ephem.next_full_moon(current_date)
        full_moon_date = ephem.localtime(full_moon)
        if full_moon_date <= end_date:
            date_range = [full_moon_date + timedelta(days=i) for i in range(-3, 4)]
            full_moon_dates_within_range.extend(date_range)
        current_date = full_moon_date + timedelta(days=1)
    
    return full_moon_dates_within_range

# Full moon exclusion range
start_date = '2024-03-01'
end_date = '2024-03-31'
full_moon_dates = get_full_moon_dates_within_range(start_date, end_date)
full_moon_dates_set = set(d.strftime('%Y-%m-%d') for d in full_moon_dates)

# Extract FITS data
extracted_data = []
fits_files = [os.path.join(root, file) 
              for root, _, files in os.walk(common_parent_folder) 
              for file in files if file.endswith('.fits')]

if n is not None:
    fits_files = fits_files[:n]

for fits_file_path in tqdm(fits_files, desc="Processing files"):
    file_name = os.path.basename(fits_file_path)
    try:
        with fits.open(fits_file_path) as hdul:
            header = hdul[1].header
            start_time = header.get('STARTIME', 'N/A')
            end_time = header.get('ENDTIME', 'N/A')

            fits_start_time = pd.to_datetime(start_time, errors='coerce')

            if pd.isna(fits_start_time):
                print(f"Invalid start time for {file_name}")
                continue

            if fits_start_time.strftime('%Y-%m-%d') in full_moon_dates_set:
                print(f"Skipping {file_name} due to proximity to a full moon")
                continue

            solar_angle = header.get('SOLARANG', 'N/A')
            v0_lat = header.get('V0_LAT', 'N/A')
            v1_lat = header.get('V1_LAT', 'N/A')
            v2_lat = header.get('V2_LAT', 'N/A')
            v3_lat = header.get('V3_LAT', 'N/A')
            v0_lon = header.get('V0_LON', 'N/A')
            v1_lon = header.get('V1_LON', 'N/A')
            v2_lon = header.get('V2_LON', 'N/A')
            v3_lon = header.get('V3_LON', 'N/A')

            fits_end_time = pd.to_datetime(end_time, errors='coerce')
            flare_data = solarFlare(fits_start_time.strftime('%Y-%m-%dT%H:%M:%S'),
                                    fits_end_time.strftime('%Y-%m-%dT%H:%M:%S') if fits_end_time else None)

            intensity = None
            if not flare_data.empty:
                fits_peak_time = fits_start_time + (fits_end_time - fits_start_time) / 2
                time_diff = abs(flare_data['event_peaktime'] - fits_peak_time)
                closest_match = flare_data[time_diff <= pd.Timedelta(minutes=5)]
                if not closest_match.empty:
                    intensity = closest_match['intensity'].max()

            extracted_data.append([
                file_name, start_time, end_time, solar_angle,
                v0_lat, v1_lat, v2_lat, v3_lat,
                v0_lon, v1_lon, v2_lon, v3_lon,
                intensity
            ])

    except Exception as e:
        print(f"Error processing {file_name}: {e}")

columns = [
    'Filename', 'Start Time', 'End Time', 'Solar Angle',
    'V0 Latitude', 'V1 Latitude', 'V2 Latitude', 'V3 Latitude',
    'V0 Longitude', 'V1 Longitude', 'V2 Longitude', 'V3 Longitude',
    'Intensity'
]
df = pd.DataFrame(extracted_data, columns=columns)

# Save to CSV
df.to_csv(output_csv, index=False)
print(f"Data successfully extracted and saved to {output_csv}")
