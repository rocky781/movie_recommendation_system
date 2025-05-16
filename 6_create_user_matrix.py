"""
Process MovieLens data and create user-item matrix.
"""

import pandas as pd

print("Loading MovieLens data...")
movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

print(f"Movies: {len(movies)}")
print(f"Ratings: {len(ratings)}")

print("\nCreating user-item matrix...")
user_movie_matrix = ratings.pivot(index='userId', columns='movieId', values='rating')
print(f"User-Item Matrix shape: {user_movie_matrix.shape}")

print("\nSample of user-item matrix:")
print(user_movie_matrix.iloc[:5, :5])

user_movie_matrix.to_csv('user_item_matrix.csv')
print("\nUser-item matrix saved!")
