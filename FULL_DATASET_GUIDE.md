# 📥 How to Get the Full MovieLens Dataset

## Current Status
Your project currently includes **sample data** with:
- 50 movies
- 100 ratings
- 10 users

## Full Dataset Details

### 🎬 MovieLens Latest Small (Recommended)
**Contains:**
- **9,742 movies** (1995-2018)
- **100,836 ratings**
- **610 users**
- **Size:** ~1 MB

**Download Link:** https://files.grouplens.org/datasets/movielens/ml-latest-small.zip

### Example Movies You'll Get:

**Classics:**
- The Shawshank Redemption (1994)
- The Godfather (1972)
- Pulp Fiction (1994)
- The Dark Knight (2008)
- Forrest Gump (1994)
- The Matrix (1999)
- Inception (2010)
- Fight Club (1999)
- The Lord of the Rings trilogy

**Recent Hits:**
- Interstellar (2014)
- The Grand Budapest Hotel (2014)
- Mad Max: Fury Road (2015)
- La La Land (2016)
- Dunkirk (2017)
- Three Billboards Outside Ebbing, Missouri (2017)

**Popular Series:**
- Star Wars (all movies)
- Harry Potter (all movies)
- Marvel Cinematic Universe
- James Bond series
- Pixar movies (Toy Story, Finding Nemo, Up, etc.)

And **thousands more!**

---

## 🚀 Quick Download Methods

### Method 1: Direct Browser Download (Easiest)
1. Click this link: [Download ml-latest-small.zip](https://files.grouplens.org/datasets/movielens/ml-latest-small.zip)
2. Extract the zip file
3. Copy `movies.csv` and `ratings.csv` to your project folder
4. Delete the old sample files first
5. Run `python movie_recommender.py`

### Method 2: Command Line (Linux/Mac)

```bash
# Navigate to project folder
cd movie-recommender-project

# Download and extract
curl -O https://files.grouplens.org/datasets/movielens/ml-latest-small.zip
unzip ml-latest-small.zip

# Replace sample data
rm movies.csv ratings.csv
cp ml-latest-small/movies.csv .
cp ml-latest-small/ratings.csv .

# Cleanup
rm -rf ml-latest-small ml-latest-small.zip

# Run the recommender
python movie_recommender.py
```

### Method 3: Command Line (Windows)

```powershell
# Download using PowerShell
Invoke-WebRequest -Uri "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip" -OutFile "ml-latest-small.zip"

# Extract (requires 7-Zip or similar)
Expand-Archive ml-latest-small.zip -DestinationPath .

# Copy files
del movies.csv
del ratings.csv
copy ml-latest-small\movies.csv .
copy ml-latest-small\ratings.csv .

# Cleanup
rmdir /s ml-latest-small
del ml-latest-small.zip
```

### Method 4: Python Script (Included)

```bash
python download_full_dataset.py
```

If automatic download fails, the script will show manual instructions.

---

## 📊 Even Larger Datasets (Optional)

### MovieLens 1M
- **1 million ratings**
- **3,900 movies**
- **6,040 users**
- **Size:** ~6 MB
- **Link:** https://files.grouplens.org/datasets/movielens/ml-1m.zip

### MovieLens 10M
- **10 million ratings**
- **10,000 movies**
- **72,000 users**
- **Size:** ~63 MB
- **Link:** https://files.grouplens.org/datasets/movielens/ml-10m.zip

### MovieLens 25M (Latest Full)
- **25 million ratings**
- **62,000 movies**
- **162,000 users**
- **Size:** ~250 MB
- **Link:** https://files.grouplens.org/datasets/movielens/ml-25m.zip

**Note:** For larger datasets, you may need to modify the code to handle the different file formats.

---

## ✅ Verification

After downloading, verify the files:

```python
import pandas as pd

movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

print(f"Movies: {len(movies)}")
print(f"Ratings: {len(ratings)}")
print(f"Users: {ratings['userId'].nunique()}")

# Should show:
# Movies: 9742
# Ratings: 100836
# Users: 610
```

---

## 🎯 Sample Searches You Can Do (Full Dataset)

Once you have the full dataset, try searching for:

**By Title:**
- "Inception"
- "Dark Knight"
- "Avengers"
- "Toy Story"
- "Godfather"
- "Matrix"
- "Star Wars"
- "Harry Potter"
- "Pulp Fiction"
- "Shawshank"
- "Forrest Gump"
- "Interstellar"
- "Fight Club"
- "Lord of the Rings"

**By Genre:**
- Action blockbusters
- Sci-fi classics
- Romantic comedies
- Horror films
- Documentaries
- Animated movies
- Film noir

---

## 🆘 Troubleshooting

### "File not found" error
- Make sure `movies.csv` and `ratings.csv` are in the same folder as `movie_recommender.py`

### "Network error" during download
- Try downloading manually through your browser
- Check your internet connection
- Try a different download method

### "Memory error" with larger datasets
- Stick with the "latest-small" dataset for learning
- Or increase your Python memory limit
- Or use sampling techniques in the code

---

## 📧 Need Help?

If you encounter issues:
1. Check the main README.md
2. Visit [GroupLens website](https://grouplens.org/datasets/movielens/)
3. Check the project's GitHub issues (when uploaded)

---

## 🙏 Credits

Dataset provided by **GroupLens Research** at the University of Minnesota.

**Citation:**
> F. Maxwell Harper and Joseph A. Konstan. 2015. The MovieLens Datasets: History and Context. ACM Transactions on Interactive Intelligent Systems (TiiS) 5, 4: 19:1–19:19. https://doi.org/10.1145/2827872

---

**Happy Recommending! 🎬**
