"""
Movie Recommender System
========================
This project implements both Content-Based and Collaborative Filtering
recommendation systems using the MovieLens dataset.

Author: Your Name
Date: December 2025
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse.linalg import svds
import warnings
warnings.filterwarnings('ignore')


class MovieRecommender:
    """A class implementing multiple movie recommendation strategies"""
    
    def __init__(self, movies_path, ratings_path):
        """
        Initialize the recommender system
        
        Parameters:
        -----------
        movies_path : str
            Path to movies.csv file
        ratings_path : str
            Path to ratings.csv file
        """
        self.movies = pd.read_csv(movies_path)
        self.ratings = pd.read_csv(ratings_path)
        self.user_movie_matrix = None
        self.predictions_df = None
        
        # Preprocess data
        self._preprocess_data()
        
    def _preprocess_data(self):
        """Preprocess and prepare data for recommendations"""
        # Create user-movie rating matrix
        self.user_movie_matrix = self.ratings.pivot_table(
            index='userId',
            columns='movieId',
            values='rating'
        )
        
        print(f"Dataset loaded successfully!")
        print(f"Number of movies: {len(self.movies)}")
        print(f"Number of ratings: {len(self.ratings)}")
        print(f"Number of users: {self.ratings['userId'].nunique()}")
        
    def content_based_recommendations(self, movie_title, top_n=10):
        """
        Get recommendations based on movie content (genres)
        
        Parameters:
        -----------
        movie_title : str
            Title of the movie to base recommendations on
        top_n : int
            Number of recommendations to return
            
        Returns:
        --------
        pd.DataFrame
            DataFrame with recommended movies
        """
        # Find the movie
        movie_matches = self.movies[self.movies['title'].str.contains(movie_title, case=False, na=False)]
        
        if movie_matches.empty:
            print(f"Movie '{movie_title}' not found!")
            return pd.DataFrame()
        
        # Use the first match
        movie_idx = movie_matches.index[0]
        
        # Create TF-IDF matrix based on genres
        tfidf = TfidfVectorizer(stop_words='english')
        self.movies['genres'] = self.movies['genres'].fillna('')
        tfidf_matrix = tfidf.fit_transform(self.movies['genres'])
        
        # Calculate cosine similarity
        cosine_sim = cosine_similarity(tfidf_matrix[movie_idx:movie_idx+1], tfidf_matrix).flatten()
        
        # Get top similar movies
        similar_indices = cosine_sim.argsort()[-top_n-1:-1][::-1]
        
        recommendations = self.movies.iloc[similar_indices][['title', 'genres']].copy()
        recommendations['similarity_score'] = cosine_sim[similar_indices]
        
        print(f"\n{'='*80}")
        print(f"Content-Based Recommendations for: {movie_matches.iloc[0]['title']}")
        print(f"{'='*80}")
        
        return recommendations
    
    def collaborative_filtering_recommendations(self, user_id, top_n=10):
        """
        Get recommendations using Matrix Factorization (SVD)
        
        Parameters:
        -----------
        user_id : int
            ID of the user to get recommendations for
        top_n : int
            Number of recommendations to return
            
        Returns:
        --------
        pd.DataFrame
            DataFrame with recommended movies
        """
        if user_id not in self.user_movie_matrix.index:
            print(f"User {user_id} not found!")
            return pd.DataFrame()
        
        # Fill NaN values with 0
        matrix = self.user_movie_matrix.fillna(0).values
        
        # Normalize by subtracting mean rating for each user
        user_ratings_mean = np.mean(matrix, axis=1)
        matrix_normalized = matrix - user_ratings_mean.reshape(-1, 1)
        
        # Perform SVD (k must be less than min dimension)
        k = min(50, min(matrix.shape) - 1)
        U, sigma, Vt = svds(matrix_normalized, k=k)
        sigma = np.diag(sigma)
        
        # Make predictions
        predicted_ratings = np.dot(np.dot(U, sigma), Vt) + user_ratings_mean.reshape(-1, 1)
        predictions_df = pd.DataFrame(
            predicted_ratings,
            columns=self.user_movie_matrix.columns,
            index=self.user_movie_matrix.index
        )
        
        # Get user's predictions
        user_idx = self.user_movie_matrix.index.get_loc(user_id)
        user_predictions = predictions_df.iloc[user_idx]
        
        # Get movies user hasn't rated
        user_rated = self.user_movie_matrix.loc[user_id]
        unrated_movies = user_rated[user_rated.isna()].index
        
        # Get top recommendations
        recommendations_ids = user_predictions[unrated_movies].sort_values(ascending=False).head(top_n).index
        
        recommendations = self.movies[self.movies['movieId'].isin(recommendations_ids)][['title', 'genres']].copy()
        recommendations['predicted_rating'] = recommendations['title'].map(
            lambda x: user_predictions[self.movies[self.movies['title'] == x]['movieId'].values[0]]
        )
        
        print(f"\n{'='*80}")
        print(f"Collaborative Filtering Recommendations for User {user_id}")
        print(f"{'='*80}")
        
        return recommendations.sort_values('predicted_rating', ascending=False)
    
    def hybrid_recommendations(self, user_id, movie_title, top_n=10, content_weight=0.5):
        """
        Hybrid approach combining both methods
        
        Parameters:
        -----------
        user_id : int
            ID of the user
        movie_title : str
            Title of a movie the user likes
        top_n : int
            Number of recommendations
        content_weight : float
            Weight for content-based (0-1), collaborative gets (1-content_weight)
            
        Returns:
        --------
        pd.DataFrame
            Combined recommendations
        """
        content_recs = self.content_based_recommendations(movie_title, top_n=20)
        collab_recs = self.collaborative_filtering_recommendations(user_id, top_n=20)
        
        if content_recs.empty or collab_recs.empty:
            return pd.DataFrame()
        
        # Normalize scores
        if 'similarity_score' in content_recs.columns:
            content_recs['normalized_score'] = (content_recs['similarity_score'] - content_recs['similarity_score'].min()) / \
                                               (content_recs['similarity_score'].max() - content_recs['similarity_score'].min())
        
        if 'predicted_rating' in collab_recs.columns:
            collab_recs['normalized_score'] = (collab_recs['predicted_rating'] - collab_recs['predicted_rating'].min()) / \
                                              (collab_recs['predicted_rating'].max() - collab_recs['predicted_rating'].min())
        
        # Combine scores
        hybrid = pd.concat([content_recs, collab_recs])
        hybrid = hybrid.groupby('title').agg({
            'genres': 'first',
            'normalized_score': 'mean'
        }).reset_index()
        
        hybrid['hybrid_score'] = hybrid['normalized_score']
        hybrid = hybrid.sort_values('hybrid_score', ascending=False).head(top_n)
        
        print(f"\n{'='*80}")
        print(f"Hybrid Recommendations for User {user_id} based on '{movie_title}'")
        print(f"{'='*80}")
        
        return hybrid[['title', 'genres', 'hybrid_score']]
    
    def get_user_top_rated_movies(self, user_id, top_n=5):
        """Get top rated movies by a user"""
        user_ratings = self.ratings[self.ratings['userId'] == user_id].sort_values('rating', ascending=False).head(top_n)
        top_movies = user_ratings.merge(self.movies, on='movieId')[['title', 'genres', 'rating']]
        
        print(f"\n{'='*80}")
        print(f"User {user_id}'s Top Rated Movies:")
        print(f"{'='*80}")
        
        return top_movies
    
    def popular_movies(self, top_n=10, min_ratings=100):
        """Get most popular movies based on average rating and number of ratings"""
        movie_stats = self.ratings.groupby('movieId').agg({
            'rating': ['mean', 'count']
        }).reset_index()
        
        movie_stats.columns = ['movieId', 'avg_rating', 'num_ratings']
        
        # Filter movies with minimum ratings
        popular = movie_stats[movie_stats['num_ratings'] >= min_ratings]
        popular = popular.sort_values('avg_rating', ascending=False).head(top_n)
        
        # Merge with movie titles
        popular = popular.merge(self.movies, on='movieId')[['title', 'genres', 'avg_rating', 'num_ratings']]
        
        print(f"\n{'='*80}")
        print(f"Most Popular Movies (min {min_ratings} ratings):")
        print(f"{'='*80}")
        
        return popular


def main():
    """Main function demonstrating the recommender system"""
    
    print("\n" + "="*80)
    print("MOVIE RECOMMENDER SYSTEM")
    print("="*80)
    
    # Initialize the recommender
    print("\nInitializing recommender system...")
    recommender = MovieRecommender('movies.csv', 'ratings.csv')
    
    # 1. Show popular movies
    print("\n\n1. MOST POPULAR MOVIES")
    popular = recommender.popular_movies(top_n=10)
    print(popular.to_string(index=False))
    
    # 2. Content-based recommendations
    print("\n\n2. CONTENT-BASED RECOMMENDATIONS")
    content_recs = recommender.content_based_recommendations("Toy Story", top_n=10)
    if not content_recs.empty:
        print(content_recs.to_string(index=False))
    
    # 3. Show a user's top rated movies
    user_id = 1
    print(f"\n\n3. USER {user_id}'S PREFERENCES")
    user_top = recommender.get_user_top_rated_movies(user_id, top_n=5)
    print(user_top.to_string(index=False))
    
    # 4. Collaborative filtering recommendations
    print("\n\n4. COLLABORATIVE FILTERING RECOMMENDATIONS")
    collab_recs = recommender.collaborative_filtering_recommendations(user_id, top_n=10)
    if not collab_recs.empty:
        print(collab_recs.to_string(index=False))
    
    # 5. Hybrid recommendations
    print("\n\n5. HYBRID RECOMMENDATIONS")
    hybrid_recs = recommender.hybrid_recommendations(user_id, "Toy Story", top_n=10)
    if not hybrid_recs.empty:
        print(hybrid_recs.to_string(index=False))
    
    print("\n" + "="*80)
    print("Recommendation process complete!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
