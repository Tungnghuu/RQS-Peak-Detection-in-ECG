import os
import wfdb

# 1. Define where you want ALL the files to be saved
# By default, this will create a folder named 'mitdb_dataset' in your current directory
destination_folder = './mitdb_dataset'

# 2. Automatically create the directory if it doesn't exist yet
os.makedirs(destination_folder, exist_ok=True)

print("=" * 60)
print(f"Target Directory: {os.path.abspath(destination_folder)}")
print("=" * 60)
print("Starting download of the complete MIT-BIH Arrhythmia Database...")
print("This may take 1 to 3 minutes depending on your internet connection...\n")

try:
    # 3. Download the full database to your chosen folder
    wfdb.dl_database('mitdb', dl_dir=destination_folder)
    
    print("\n" + "=" * 60)
    print("SUCCESS! Download complete.")
    print(f"All 48 patient records have been saved into: {destination_folder}")
    print("=" * 60)
    
    # 4. Quick verification: Count the downloaded files
    total_files = len(os.listdir(destination_folder))
    print(f"Total individual files found in folder: {total_files}")
    print("Each record includes a .dat (signal), .hea (header), and .atr (annotation) file.")

except Exception as e:
    print(f"\nAn error occurred during download: {e}")
    print("Please verify your internet connection and try running the script again.")
