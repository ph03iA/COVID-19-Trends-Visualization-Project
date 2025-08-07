import requests
import os
from tqdm import tqdm

def download_owid_dataset():
    """Download the OWID COVID-19 dataset"""
    
    # OWID COVID-19 dataset URL
    url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
    filename = "owid-covid-data.csv"
    
    print("🔄 Downloading OWID COVID-19 dataset...")
    print(f"URL: {url}")
    print(f"File: {filename}")
    
    try:
        # Download with progress bar
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        # Get file size for progress bar
        total_size = int(response.headers.get('content-length', 0))
        
        with open(filename, 'wb') as file, tqdm(
            desc=filename,
            total=total_size,
            unit='iB',
            unit_scale=True,
            unit_divisor=1024,
        ) as pbar:
            for data in response.iter_content(chunk_size=1024):
                size = file.write(data)
                pbar.update(size)
        
        print(f"✅ Dataset downloaded successfully!")
        print(f"📁 File saved as: {filename}")
        
        # Check file size
        file_size = os.path.getsize(filename) / (1024 * 1024)  # MB
        print(f"📊 File size: {file_size:.2f} MB")
        
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error downloading dataset: {e}")
        print("\n📋 Manual download instructions:")
        print("1. Go to: https://ourworldindata.org/covid-19")
        print("2. Click 'Download the data'")
        print("3. Save the file as 'owid-covid-data.csv' in this directory")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("🦠 OWID COVID-19 Dataset Downloader")
    print("="*40)
    
    # Check if file already exists
    if os.path.exists("owid-covid-data.csv"):
        print("⚠️  Dataset file already exists!")
        response = input("Do you want to download again? (y/n): ")
        if response.lower() != 'y':
            print("✅ Using existing dataset file.")
            exit()
    
    # Download the dataset
    success = download_owid_dataset()
    
    if success:
        print("\n🎉 Ready to run the COVID-19 visualization!")
        print("Run: python covid_trends_visualization.py")
    else:
        print("\n❌ Please download the dataset manually and try again.")
