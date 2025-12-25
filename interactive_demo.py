"""
Interactive Movie Recommender Demo
===================================
This script provides an interactive interface to explore the recommender system.
"""

from movie_recommender import MovieRecommender
import sys
import pandas as pd
import os

# File to store custom users
USER_DATA_FILE = 'custom_users.csv'

def load_custom_users():
    """Load custom users from file"""
    if os.path.exists(USER_DATA_FILE):
        return pd.read_csv(USER_DATA_FILE)
    else:
        # Create empty DataFrame with proper structure including name
        return pd.DataFrame(columns=['userId', 'name', 'movieId', 'rating', 'timestamp'])

def save_custom_users(user_ratings_df):
    """Save custom users to file"""
    user_ratings_df.to_csv(USER_DATA_FILE, index=False)

def get_next_user_id(recommender, custom_users_df):
    """Get the next available user ID"""
    max_original = recommender.ratings['userId'].max()
    if not custom_users_df.empty:
        max_custom = custom_users_df['userId'].max()
        return max(max_original, max_custom) + 1
    return max_original + 1

def print_menu():
    """Display menu options"""
    print("\n" + "="*80)
    print("MOVIE RECOMMENDER - INTERACTIVE MODE")
    print("="*80)
    print("\n1. Get content-based recommendations for a movie")
    print("2. Get personalized recommendations for a user")
    print("3. View popular movies")
    print("4. View user's top-rated movies")
    print("5. Get hybrid recommendations")
    print("6. User Management (Add/View users)")
    print("7. Exit")
    print("="*80)

def user_management_menu(recommender, custom_users_df):
    """Handle user management submenu"""
    while True:
        print("\n" + "="*80)
        print("USER MANAGEMENT")
        print("="*80)
        print("\n1. Create new user")
        print("2. View all users")
        print("3. Add ratings for existing user")
        print("4. View user's ratings")
        print("5. Back to main menu")
        print("="*80)
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            # Create new user
            print("\n" + "-"*80)
            print("CREATE NEW USER")
            print("-"*80)
            
            new_user_id = get_next_user_id(recommender, custom_users_df)
            user_name = input("Enter user name: ").strip()
            
            if not user_name:
                user_name = f"User_{new_user_id}"
                print(f"No name provided. Using default: {user_name}")
            
            print(f"\nCreating user with ID: {new_user_id}")
            print(f"Name: {user_name}")
            
            # Add ratings for the new user
            print("\nLet's add some movie ratings for this user.")
            print("(This helps the system understand their preferences)")
            
            ratings_added, updated_custom_df = add_ratings_for_user(recommender, custom_users_df, new_user_id, user_name)
            
            if ratings_added > 0:
                custom_users_df = updated_custom_df
                print(f"\n✓ User {new_user_id} ({user_name}) created successfully with {ratings_added} ratings!")
                # Reload recommender with new data
                merged_ratings = pd.concat([recommender.ratings, custom_users_df], ignore_index=True)
                recommender.ratings = merged_ratings
                recommender._preprocess_data()
            else:
                print("\nNo ratings added. User not created.")
        
        elif choice == '2':
            # View all users
            print("\n" + "-"*80)
            print("ALL USERS")
            print("-"*80)
            
            all_user_ids = recommender.ratings['userId'].unique()
            custom_user_ids = custom_users_df['userId'].unique() if not custom_users_df.empty else []
            
            print(f"\nOriginal users: {len([u for u in all_user_ids if u not in custom_user_ids])}")
            print(f"Custom users: {len(custom_user_ids)}")
            print(f"Total users: {len(all_user_ids)}")
            
            if len(custom_user_ids) > 0:
                print("\nCustom Users:")
                print("-"*80)
                # Get unique user info
                user_info = custom_users_df.groupby('userId').agg({
                    'name': 'first',
                    'rating': 'count'
                }).reset_index()
                user_info.columns = ['User ID', 'Name', 'Number of Ratings']
                print(user_info.to_string(index=False))
        
        elif choice == '3':
            # Add ratings for existing user
            print("\n" + "-"*80)
            try:
                user_id = int(input("Enter user ID: ").strip())
                if user_id in recommender.ratings['userId'].values:
                    # Get user name if it exists
                    user_name = None
                    if user_id in custom_users_df['userId'].values:
                        user_name = custom_users_df[custom_users_df['userId'] == user_id]['name'].iloc[0]
                    else:
                        user_name = f"User_{user_id}"
                    
                    ratings_added, updated_custom_df = add_ratings_for_user(recommender, custom_users_df, user_id, user_name)
                    if ratings_added > 0:
                        custom_users_df = updated_custom_df
                        print(f"\n✓ Added {ratings_added} new ratings for user {user_id} ({user_name})!")
                        # Reload recommender
                        merged_ratings = pd.concat([recommender.ratings, custom_users_df], ignore_index=True)
                        recommender.ratings = merged_ratings
                        recommender._preprocess_data()
                else:
                    print(f"\nUser {user_id} not found.")
            except ValueError:
                print("\nInvalid user ID.")
        
        elif choice == '4':
            # View user's ratings
            print("\n" + "-"*80)
            try:
                user_id = int(input("Enter user ID: ").strip())
                user_ratings = recommender.ratings[recommender.ratings['userId'] == user_id]
                
                if not user_ratings.empty:
                    # Get user name if exists
                    user_name = "Unknown"
                    if user_id in custom_users_df['userId'].values:
                        user_name = custom_users_df[custom_users_df['userId'] == user_id]['name'].iloc[0]
                    
                    user_ratings_with_titles = user_ratings.merge(
                        recommender.movies[['movieId', 'title', 'genres']], 
                        on='movieId'
                    ).sort_values('rating', ascending=False)
                    
                    print(f"\nUser {user_id} ({user_name})'s Ratings ({len(user_ratings)} total):")
                    print("-"*80)
                    print(user_ratings_with_titles[['title', 'genres', 'rating']].to_string(index=False))
                else:
                    print(f"\nNo ratings found for user {user_id}")
            except ValueError:
                print("\nInvalid user ID.")
        
        elif choice == '5':
            # Back to main menu
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")
    
    return custom_users_df

def add_ratings_for_user(recommender, custom_users_df, user_id, user_name):
    """Add ratings for a specific user"""
    import time
    ratings_added = 0
    
    print("\nSearch for movies to rate (type 'done' when finished)")
    
    while True:
        print("\n" + "-"*80)
        movie_search = input("Enter movie title to rate (or 'done'): ").strip()
        
        if movie_search.lower() == 'done':
            break
        
        # Search for movie
        matches = recommender.movies[
            recommender.movies['title'].str.contains(movie_search, case=False, na=False)
        ]
        
        if matches.empty:
            print(f"No movies found matching '{movie_search}'")
            continue
        
        if len(matches) == 1:
            movie = matches.iloc[0]
        else:
            # Multiple matches - show options
            print(f"\nFound {len(matches)} matches:")
            for idx, row in matches.head(10).iterrows():
                print(f"  {idx}. {row['title']} ({row['genres']})")
            
            try:
                choice_idx = int(input("\nEnter the number of the movie: ").strip())
                if choice_idx not in matches.index:
                    print("Invalid selection.")
                    continue
                movie = matches.loc[choice_idx]
            except ValueError:
                print("Invalid input.")
                continue
        
        # Get rating
        print(f"\nSelected: {movie['title']}")
        try:
            rating = float(input("Enter rating (0.5 to 5.0): ").strip())
            if not (0.5 <= rating <= 5.0):
                print("Rating must be between 0.5 and 5.0")
                continue
            
            # Add rating with name
            new_rating = pd.DataFrame([{
                'userId': user_id,
                'name': user_name,
                'movieId': movie['movieId'],
                'rating': rating,
                'timestamp': int(time.time())
            }])
            
            custom_users_df = pd.concat([custom_users_df, new_rating], ignore_index=True)
            save_custom_users(custom_users_df)
            ratings_added += 1
            
            print(f"✓ Rating added! ({ratings_added} total)")
            
        except ValueError:
            print("Invalid rating.")
    
    return ratings_added, custom_users_df

def main():
    """Main interactive function"""
    try:
        # Initialize recommender
        print("\nLoading movie recommender system...")
        recommender = MovieRecommender('movies.csv', 'ratings.csv')
        
        # Load custom users
        custom_users_df = load_custom_users()
        if not custom_users_df.empty:
            print(f"\n✓ Loaded {len(custom_users_df)} custom ratings")
            # Merge with original data
            recommender.ratings = pd.concat([recommender.ratings, custom_users_df], ignore_index=True)
            recommender._preprocess_data()
        
        print("\n✓ System loaded successfully!")
        
        while True:
            print_menu()
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                # Content-based recommendations with loop
                while True:
                    print("\n" + "-"*80)
                    movie_title = input("Enter a movie title (or 'back' to return to main menu): ").strip()
                    
                    if movie_title.lower() == 'back':
                        break
                    
                    if movie_title:
                        # Search for movies matching the input
                        matches = recommender.movies[
                            recommender.movies['title'].str.contains(movie_title, case=False, na=False)
                        ]
                        
                        if matches.empty:
                            print(f"\n✗ No movies found matching '{movie_title}'")
                            print("\nSuggestion: Try searching for:")
                            print("- Toy Story")
                            print("- Heat")
                            print("- Braveheart")
                        elif len(matches) == 1:
                            # Only one match - show recommendations directly
                            selected_movie = matches.iloc[0]['title']
                            # Get recommendations by using a unique part of the title
                            recs = recommender.content_based_recommendations(selected_movie.split('(')[0].strip(), top_n=10)
                            if not recs.empty:
                                print(f"\n✓ Recommendations for: {selected_movie}")
                                print("-"*80)
                                print(recs.to_string(index=False))
                        else:
                            # Multiple matches - let user choose
                            print(f"\n✓ Found {len(matches)} movies matching '{movie_title}':")
                            print("-"*80)
                            
                            # Create a list to store matches for selection
                            matches_list = []
                            for idx, (_, row) in enumerate(matches.iterrows(), 1):
                                print(f"{idx:3d}. {row['title']:<60} ({row['genres']})")
                                matches_list.append(row)
                            
                            print("-"*80)
                            try:
                                choice_num = input(f"\nEnter number (1-{len(matches)}) to get recommendations [or 'cancel']: ").strip()
                                
                                if choice_num.lower() == 'cancel':
                                    continue
                                
                                choice_num = int(choice_num)
                                if 1 <= choice_num <= len(matches):
                                    selected_movie = matches_list[choice_num - 1]['title']
                                    # Use the title without year for better matching
                                    search_title = selected_movie.split('(')[0].strip()
                                    recs = recommender.content_based_recommendations(search_title, top_n=10)
                                    if not recs.empty:
                                        print(f"\n✓ Recommendations for: {selected_movie}")
                                        print("-"*80)
                                        print(recs.to_string(index=False))
                                else:
                                    print(f"\nInvalid choice. Please enter a number between 1 and {len(matches)}")
                            except ValueError:
                                print("\nInvalid input. Please enter a number.")
                        
                        print("\n" + "-"*80)
                        continue_choice = input("\nCheck another movie? (y/n): ").strip().lower()
                        if continue_choice != 'y':
                            break
                
            elif choice == '2':
                # Collaborative filtering
                print("\n" + "-"*80)
                try:
                    user_id = int(input("Enter user ID: ").strip())
                    if user_id in recommender.ratings['userId'].values:
                        recs = recommender.collaborative_filtering_recommendations(user_id, top_n=10)
                        if not recs.empty:
                            print("\n✓ Recommendations:")
                            print(recs.to_string(index=False))
                    else:
                        print(f"\nUser {user_id} not found.")
                        print("Use option 6 to create a new user or view existing users.")
                except ValueError:
                    print("\nInvalid input. Please enter a number.")
                
            elif choice == '3':
                # Popular movies
                print("\n" + "-"*80)
                try:
                    min_ratings = int(input("Minimum number of ratings (default 5): ").strip() or "5")
                    popular = recommender.popular_movies(top_n=10, min_ratings=min_ratings)
                    print("\n✓ Popular Movies:")
                    print(popular.to_string(index=False))
                except ValueError:
                    print("\nInvalid input. Using default (5 ratings)")
                    popular = recommender.popular_movies(top_n=10, min_ratings=5)
                    print("\n✓ Popular Movies:")
                    print(popular.to_string(index=False))
                
            elif choice == '4':
                # User's top movies
                print("\n" + "-"*80)
                try:
                    user_id = int(input("Enter user ID: ").strip())
                    if user_id in recommender.ratings['userId'].values:
                        top_movies = recommender.get_user_top_rated_movies(user_id, top_n=5)
                        print("\n✓ Top Rated Movies:")
                        print(top_movies.to_string(index=False))
                    else:
                        print(f"\nUser {user_id} not found.")
                except ValueError:
                    print("\nInvalid input. Please enter a number.")
                
            elif choice == '5':
                # Hybrid recommendations
                print("\n" + "-"*80)
                try:
                    user_id = int(input("Enter user ID: ").strip())
                    
                    if user_id not in recommender.ratings['userId'].values:
                        print(f"\nUser {user_id} not found.")
                        continue
                    
                    movie_title = input("Enter a movie title they like: ").strip()
                    
                    if movie_title:
                        # Search for movies matching the input
                        matches = recommender.movies[
                            recommender.movies['title'].str.contains(movie_title, case=False, na=False)
                        ]
                        
                        if matches.empty:
                            print(f"\n✗ No movies found matching '{movie_title}'")
                        elif len(matches) == 1:
                            # Only one match - show recommendations directly
                            selected_movie = matches.iloc[0]['title']
                            search_title = selected_movie.split('(')[0].strip()
                            recs = recommender.hybrid_recommendations(user_id, search_title, top_n=10)
                            if not recs.empty:
                                print(f"\n✓ Hybrid Recommendations based on: {selected_movie}")
                                print("-"*80)
                                print(recs.to_string(index=False))
                        else:
                            # Multiple matches - let user choose
                            print(f"\n✓ Found {len(matches)} movies matching '{movie_title}':")
                            print("-"*80)
                            
                            # Create a list to store matches
                            matches_list = []
                            for idx, (_, row) in enumerate(matches.iterrows(), 1):
                                print(f"{idx:3d}. {row['title']:<60} ({row['genres']})")
                                matches_list.append(row)
                            
                            print("-"*80)
                            try:
                                choice_num = input(f"\nEnter number (1-{len(matches)}) [or 'cancel']: ").strip()
                                
                                if choice_num.lower() == 'cancel':
                                    continue
                                
                                choice_num = int(choice_num)
                                if 1 <= choice_num <= len(matches):
                                    selected_movie = matches_list[choice_num - 1]['title']
                                    search_title = selected_movie.split('(')[0].strip()
                                    recs = recommender.hybrid_recommendations(user_id, search_title, top_n=10)
                                    if not recs.empty:
                                        print(f"\n✓ Hybrid Recommendations based on: {selected_movie}")
                                        print("-"*80)
                                        print(recs.to_string(index=False))
                                else:
                                    print(f"\nInvalid choice. Please enter a number between 1 and {len(matches)}")
                            except ValueError:
                                print("\nInvalid input. Please enter a number.")
                except ValueError:
                    print("\nInvalid input.")
            
            elif choice == '6':
                # User Management
                custom_users_df = user_management_menu(recommender, custom_users_df)
                
            elif choice == '7':
                print("\n" + "="*80)
                print("Thank you for using the Movie Recommender System!")
                print("="*80 + "\n")
                sys.exit(0)
            
            else:
                print("\nInvalid choice. Please enter a number between 1 and 7.")
            
            input("\nPress Enter to continue...")
    
    except FileNotFoundError:
        print("\nError: Movie data files not found!")
        print("Please run 'python download_data.py' first or ensure movies.csv and ratings.csv exist.")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n" + "="*80)
        print("Program interrupted. Goodbye!")
        print("="*80 + "\n")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()