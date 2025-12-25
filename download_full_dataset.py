"""
Download Full MovieLens Dataset
================================
This script provides multiple methods to download the full MovieLens dataset.
"""

import os
import sys

def show_instructions():
    """Display manual download instructions"""
    print("\n" + "="*80)
    print("MOVIELENS FULL DATASET DOWNLOAD INSTRUCTIONS")
    print("="*80)
    
    print("\n📦 DATASET INFORMATION:")
    print("-" * 80)
    print("Dataset: MovieLens Latest Small Dataset")
    print("Size: ~1 MB (zip file)")
    print("Contains:")
    print("  - 9,742 movies")
    print("  - 100,836 ratings")
    print("  - 610 users")
    print("  - Time span: 1995-2018")
    print("  - Genres, tags, and timestamps")
    
    print("\n📥 DOWNLOAD OPTIONS:")
    print("-" * 80)
    
    print("\n🔹 OPTION 1: Direct Download (Recommended)")
    print("   1. Open your web browser")
    print("   2. Go to: https://files.grouplens.org/datasets/movielens/ml-latest-small.zip")
    print("   3. The zip file will download automatically")
    print("   4. Extract the zip file")
    print("   5. Copy 'movies.csv' and 'ratings.csv' to this project folder")
    print("   6. Delete the sample movies.csv and ratings.csv first if they exist")
    
    print("\n🔹 OPTION 2: From GroupLens Website")
    print("   1. Visit: https://grouplens.org/datasets/movielens/latest/")
    print("   2. Click 'ml-latest-small.zip' download link")
    print("   3. Extract and copy files as above")
    
    print("\n🔹 OPTION 3: Using wget (Linux/Mac)")
    print("   Run these commands in terminal:")
    print("   ```")
    print("   wget https://files.grouplens.org/datasets/movielens/ml-latest-small.zip")
    print("   unzip ml-latest-small.zip")
    print("   cp ml-latest-small/movies.csv .")
    print("   cp ml-latest-small/ratings.csv .")
    print("   rm -rf ml-latest-small ml-latest-small.zip")
    print("   ```")
    
    print("\n🔹 OPTION 4: Using curl (Linux/Mac)")
    print("   Run these commands in terminal:")
    print("   ```")
    print("   curl -O https://files.grouplens.org/datasets/movielens/ml-latest-small.zip")
    print("   unzip ml-latest-small.zip")
    print("   cp ml-latest-small/movies.csv .")
    print("   cp ml-latest-small/ratings.csv .")
    print("   rm -rf ml-latest-small ml-latest-small.zip")
    print("   ```")
    
    print("\n🔹 OPTION 5: Python with requests (if installed)")
    print("   Run: python download_with_requests.py")
    
    print("\n📁 AFTER DOWNLOAD:")
    print("-" * 80)
    print("Your project folder should have:")
    print("  ✓ movies.csv (9,742 movies)")
    print("  ✓ ratings.csv (100,836 ratings)")
    print("\nThen run: python movie_recommender.py")
    
    print("\n💡 LARGER DATASETS (Optional):")
    print("-" * 80)
    print("For even more data, you can download:")
    print("  • MovieLens 1M:   https://files.grouplens.org/datasets/movielens/ml-1m.zip")
    print("    (1 million ratings, 3,900 movies, 6,040 users)")
    print("  • MovieLens 10M:  https://files.grouplens.org/datasets/movielens/ml-10m.zip")
    print("    (10 million ratings, 10,000 movies, 72,000 users)")
    print("  • MovieLens 25M:  https://files.grouplens.org/datasets/movielens/ml-25m.zip")
    print("    (25 million ratings, 62,000 movies, 162,000 users)")
    
    print("\n" + "="*80)
    print("Need help? Check the README.md file for more details!")
    print("="*80 + "\n")

def try_automatic_download():
    """Attempt automatic download using urllib"""
    try:
        import urllib.request
        import zipfile
        
        url = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
        zip_file = "ml-latest-small.zip"
        
        print("\n🔄 Attempting automatic download...")
        print(f"URL: {url}")
        
        # Try to download
        urllib.request.urlretrieve(url, zip_file)
        print("✓ Downloaded successfully!")
        
        # Extract
        print("📂 Extracting files...")
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall('.')
        
        # Move files
        dataset_dir = "ml-latest-small"
        if os.path.exists(f"{dataset_dir}/movies.csv"):
            # Remove sample data first
            if os.path.exists("movies.csv"):
                os.remove("movies.csv")
            if os.path.exists("ratings.csv"):
                os.remove("ratings.csv")
            
            os.rename(f"{dataset_dir}/movies.csv", "movies.csv")
            os.rename(f"{dataset_dir}/ratings.csv", "ratings.csv")
            print("✓ Files extracted successfully!")
        
        # Cleanup
        os.remove(zip_file)
        import shutil
        if os.path.exists(dataset_dir):
            shutil.rmtree(dataset_dir)
        
        print("\n" + "="*80)
        print("✅ FULL DATASET DOWNLOADED SUCCESSFULLY!")
        print("="*80)
        print("\nDataset statistics:")
        
        # Show stats
        import pandas as pd
        movies = pd.read_csv("movies.csv")
        ratings = pd.read_csv("ratings.csv")
        
        print(f"  📽️  Movies: {len(movies):,}")
        print(f"  ⭐ Ratings: {len(ratings):,}")
        print(f"  👥 Users: {ratings['userId'].nunique():,}")
        print(f"\n✓ You can now run: python movie_recommender.py")
        print("="*80 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Automatic download failed: {e}")
        print("\nFalling back to manual instructions...\n")
        return False

def main():
    """Main function"""
    print("\n" + "="*80)
    print("MOVIELENS DATASET DOWNLOADER")
    print("="*80)
    
    # Try automatic download first
    success = try_automatic_download()
    
    # If failed, show manual instructions
    if not success:
        show_instructions()

if __name__ == "__main__":
    main()
