"""
Dataset Download Helper for Fake News Detection System
======================================================

This script helps download the Kaggle Fake News dataset.

Requirements:
- Kaggle account: https://www.kaggle.com
- Kaggle API key

Steps to get Kaggle API key:
1. Go to https://www.kaggle.com/settings/account
2. Click "Create New API Token"
3. This downloads kaggle.json
4. Place it in C:\Users\<YourUsername>\.kaggle\ (Windows)
   or ~/.kaggle/ (Mac/Linux)

Usage:
    python download_dataset.py

This will download and extract the dataset to dataset/ folder.
"""

import os
import sys
import subprocess

def install_kaggle():
    """Install kaggle CLI if not installed."""
    print("Installing Kaggle CLI...")
    try:
        import kaggle
        print("✅ Kaggle CLI already installed")
        return True
    except ImportError:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "kaggle"])
            print("✅ Kaggle CLI installed")
            return True
        except:
            print("❌ Failed to install Kaggle CLI")
            return False

def check_kaggle_api():
    """Check if Kaggle API is configured."""
    import os
    
    if os.name == 'nt':  # Windows
        kaggle_json = os.path.expanduser("~\\.kaggle\\kaggle.json")
    else:  # Mac/Linux
        kaggle_json = os.path.expanduser("~/.kaggle/kaggle.json")
    
    if os.path.exists(kaggle_json):
        print("✅ Kaggle API credentials found")
        return True
    else:
        print("❌ Kaggle API credentials not found")
        print("\nTo set up Kaggle API:")
        print("1. Go to https://www.kaggle.com/settings/account")
        print("2. Click 'Create New API Token'")
        print("3. Save kaggle.json to ~/.kaggle/")
        return False

def download_dataset():
    """Download the fake news dataset from Kaggle."""
    try:
        print("Downloading Fake News dataset from Kaggle...")
        print("This may take a few minutes...")
        
        # Download using Kaggle CLI
        os.system('kaggle datasets download -d mrisdal/fake-news')
        
        print("\n✅ Download complete!")
        return True
    except Exception as e:
        print(f"❌ Failed to download: {e}")
        return False

def extract_dataset():
    """Extract downloaded dataset."""
    import zipfile
    
    try:
        zip_file = "fake-news.zip"
        extract_to = "dataset"
        
        if os.path.exists(zip_file):
            print(f"Extracting {zip_file}...")
            
            os.makedirs(extract_to, exist_ok=True)
            
            with zipfile.ZipFile(zip_file, 'r') as zip_ref:
                zip_ref.extractall(extract_to)
            
            print(f"✅ Extract complete to {extract_to}/")
            
            # Remove zip file
            os.remove(zip_file)
            print(f"Cleaned up {zip_file}")
            
            return True
        else:
            print(f"❌ {zip_file} not found")
            return False
    except Exception as e:
        print(f"❌ Failed to extract: {e}")
        return False

def verify_dataset():
    """Verify the dataset was downloaded successfully."""
    import pandas as pd
    
    dataset_files = []
    
    # Look for CSV files in dataset folder
    for file in os.listdir("dataset"):
        if file.endswith(".csv"):
            dataset_files.append(file)
            filepath = os.path.join("dataset", file)
            
            try:
                df = pd.read_csv(filepath)
                size_mb = os.path.getsize(filepath) / (1024*1024)
                print(f"\n📊 Found: {file}")
                print(f"   Size: {size_mb:.1f} MB")
                print(f"   Rows: {len(df):,}")
                print(f"   Columns: {list(df.columns)}")
            except Exception as e:
                print(f"❌ Error reading {file}: {e}")
    
    if dataset_files:
        print(f"\n✅ Dataset verification successful!")
        print(f"Found {len(dataset_files)} CSV file(s)")
        return True
    else:
        print("❌ No CSV files found in dataset folder")
        return False

def main():
    """Main function."""
    print("="*60)
    print("  KAGGLE FAKE NEWS DATASET DOWNLOADER")
    print("="*60)
    print()
    
    # Step 1: Install Kaggle CLI
    print("[1/4] Installing Kaggle CLI...")
    if not install_kaggle():
        print("Please install kaggle: pip install kaggle")
        return False
    
    # Step 2: Check API configuration
    print("\n[2/4] Checking Kaggle API credentials...")
    if not check_kaggle_api():
        return False
    
    # Step 3: Download dataset
    print("\n[3/4] Downloading dataset...")
    if not download_dataset():
        return False
    
    # Step 4: Extract dataset
    print("\n[4/4] Extracting dataset...")
    if not extract_dataset():
        return False
    
    # Verify
    print("\n[5/5] Verifying dataset...")
    verify_dataset()
    
    print("\n" + "="*60)
    print("✅ SETUP COMPLETE!")
    print("="*60)
    print("\nYou can now:")
    print("1. Open app in Streamlit")
    print("2. Go to 'Train Model' page")
    print("3. Upload the CSV file from dataset/")
    print("4. Click 'Start Training'")
    print("\n" + "="*60+"\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDownload cancelled by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
