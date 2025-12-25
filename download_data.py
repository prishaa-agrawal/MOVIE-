"""
Download MovieLens Dataset
===========================
This script downloads the MovieLens 100K dataset and extracts the required files.
"""

import os
import urllib.request
import zipfile

def download_movielens_data():
    """Download and extract MovieLens dataset"""
    
    # MovieLens 100K dataset URL
    url = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
    zip_file = "ml-latest-small.zip"
    
    print("Downloading MovieLens dataset...")
    print(f"URL: {url}")
    
    # Download the file
    urllib.request.urlretrieve(url, zip_file)
    print(f"Downloaded {zip_file}")
    
    # Extract the zip file
    print("Extracting files...")
    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
        zip_ref.extractall('.')
    
    # Move files to current directory
    dataset_dir = "ml-latest-small"
    
    if os.path.exists(f"{dataset_dir}/movies.csv"):
        os.rename(f"{dataset_dir}/movies.csv", "movies.csv")
        print("✓ movies.csv extracted")
    
    if os.path.exists(f"{dataset_dir}/ratings.csv"):
        os.rename(f"{dataset_dir}/ratings.csv", "ratings.csv")
        print("✓ ratings.csv extracted")
    
    # Clean up
    os.remove(zip_file)
    print(f"✓ Cleaned up {zip_file}")
    
    # Remove empty directory
    import shutil
    if os.path.exists(dataset_dir):
        shutil.rmtree(dataset_dir)
    
    print("\n" + "="*60)
    print("Dataset downloaded and ready to use!")
    print("="*60)
    print("\nFiles created:")
    print("  - movies.csv")
    print("  - ratings.csv")
    print("\nYou can now run: python movie_recommender.py")
    print("="*60)

if __name__ == "__main__":
    download_movielens_data()
