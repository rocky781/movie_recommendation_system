"""
Load MovieLens dataset from reference repo.
"""

import pandas as pd

print("Loading MovieLens dataset...")
movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

print(f"Movies: {len(movies)}")
print(f"Ratings: {len(ratings)}")

print("\nMovies sample:")
print(movies.head())

print("\nRatings sample:")
print(ratings.head())

print("\nDataset loaded successfully!")
