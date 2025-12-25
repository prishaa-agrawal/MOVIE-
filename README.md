# 🎬 Movie Recommender System

A machine learning project that implements multiple movie recommendation algorithms using the MovieLens dataset. This system demonstrates both **Content-Based Filtering** and **Collaborative Filtering** approaches, along with a hybrid recommendation strategy.

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## 📋 Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Dataset](#dataset)
- [Project Structure](#project-structure)
- [Examples](#examples)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **Content-Based Filtering**: Recommends movies similar to a given movie based on genres
- **Collaborative Filtering**: Uses Matrix Factorization (SVD) to predict user preferences
- **Hybrid Recommendations**: Combines both approaches for better accuracy
- **Popular Movies**: Shows trending movies based on ratings
- **User Analysis**: Displays user's top-rated movies and preferences

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/movie-recommender.git
   cd movie-recommender
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download the dataset**
   
   **Option A: Automatic Download (if network allows)**
   ```bash
   python download_data.py
   ```
   
   **Option B: Manual Download**
   - Visit [MovieLens Latest Small Dataset](https://grouplens.org/datasets/movielens/latest/)
   - Download `ml-latest-small.zip`
   - Extract the zip file
   - Copy `movies.csv` and `ratings.csv` to the project directory
   
   **Option C: Use Sample Data (for testing)**
   - Sample data files are included for quick testing
   - These contain 50 movies and 100 ratings for demonstration purposes

## 💻 Usage

### Basic Usage

Run the main script to see all recommendation types in action:

```bash
python movie_recommender.py
```

### Using as a Library

```python
from movie_recommender import MovieRecommender

# Initialize the recommender
recommender = MovieRecommender('movies.csv', 'ratings.csv')

# Get content-based recommendations
content_recs = recommender.content_based_recommendations("Inception", top_n=10)
print(content_recs)

# Get collaborative filtering recommendations for a user
user_recs = recommender.collaborative_filtering_recommendations(user_id=1, top_n=10)
print(user_recs)

# Get hybrid recommendations
hybrid_recs = recommender.hybrid_recommendations(
    user_id=1, 
    movie_title="The Matrix", 
    top_n=10
)
print(hybrid_recs)

# See what a user likes
user_favorites = recommender.get_user_top_rated_movies(user_id=1, top_n=5)
print(user_favorites)

# Get popular movies
popular = recommender.popular_movies(top_n=10, min_ratings=100)
print(popular)
```

## 🧠 How It Works

### 1. Content-Based Filtering

Uses **TF-IDF** (Term Frequency-Inverse Document Frequency) vectorization on movie genres to find similar movies.

- Converts genres into numerical vectors
- Calculates cosine similarity between movies
- Recommends movies with highest similarity scores

**Best for**: Finding movies similar to one you already like

### 2. Collaborative Filtering

Implements **Matrix Factorization** using **Singular Value Decomposition (SVD)**.

- Creates a user-movie rating matrix
- Decomposes the matrix to find latent features
- Predicts ratings for unwatched movies
- Recommends movies with highest predicted ratings

**Best for**: Discovering new movies based on users with similar tastes

### 3. Hybrid Approach

Combines both methods by:
- Normalizing scores from both algorithms
- Averaging the scores
- Providing balanced recommendations

**Best for**: Most accurate and diverse recommendations

## 📊 Dataset

This project uses the **MovieLens Latest Small Dataset** which contains:

- **9,000+** movies
- **100,000+** ratings
- **600+** users
- Ratings from 0.5 to 5.0 stars
- Movie genres and metadata

**Source**: [GroupLens Research](https://grouplens.org/datasets/movielens/)

## 📁 Project Structure

```
movie-recommender/
│
├── movie_recommender.py    # Main recommender system implementation
├── download_data.py        # Script to download MovieLens dataset
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
│
├── movies.csv             # Movie metadata (generated after download)
├── ratings.csv            # User ratings (generated after download)
│
└── examples/              # Example usage scripts (optional)
    └── custom_demo.py
```

## 📝 Examples

### Example Output

```
================================================================================
MOVIE RECOMMENDER SYSTEM
================================================================================

Dataset loaded successfully!
Number of movies: 9742
Number of ratings: 100836
Number of users: 610


1. MOST POPULAR MOVIES
================================================================================
                                    title                genres  avg_rating  num_ratings
                         Shawshank Redemption, The    Crime|Drama        4.43          317
                                        Godfather, The    Crime|Drama        4.36          192
                                   Usual Suspects, The  Crime|Mystery        4.33          198
...

2. CONTENT-BASED RECOMMENDATIONS
================================================================================
Content-Based Recommendations for: Toy Story (1995)
================================================================================
                                    title                          genres  similarity_score
                                Toy Story 2    Adventure|Animation|Children            0.89
                    Monsters, Inc.           Adventure|Animation|Children            0.81
                    Finding Nemo             Adventure|Animation|Children            0.78
...
```

## 🔧 Customization

You can customize the recommender by modifying parameters:

```python
# Adjust number of recommendations
recommender.content_based_recommendations("Movie Title", top_n=20)

# Change minimum ratings threshold for popular movies
recommender.popular_movies(top_n=15, min_ratings=50)

# Adjust hybrid weights (0.0 to 1.0)
recommender.hybrid_recommendations(
    user_id=1, 
    movie_title="Movie Title",
    content_weight=0.7  # 70% content, 30% collaborative
)
```

## 🤝 Contributing

Contributions are welcome! Here are some ways you can contribute:

1. Add more recommendation algorithms (e.g., deep learning-based)
2. Implement evaluation metrics (RMSE, Precision@K, etc.)
3. Add a web interface using Flask/Streamlit
4. Improve documentation
5. Add unit tests

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **GroupLens Research** for providing the MovieLens dataset
- **scikit-learn** and **scipy** communities for excellent ML libraries

## 📧 Contact

Your Name - your.email@example.com

Project Link: [https://github.com/yourusername/movie-recommender](https://github.com/yourusername/movie-recommender)

---

⭐ If you found this project helpful, please consider giving it a star!
