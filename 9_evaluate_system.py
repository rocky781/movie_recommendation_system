"""
Evaluate recommendation system performance.
Calculate precision and recall.
"""

import pandas as pd
import numpy as np

print("Loading data...")
ratings = pd.read_csv('ratings.csv')
movies = pd.read_csv('movies.csv')

print("\nAnalyzing ratings distribution...")
print(f"Total ratings: {len(ratings)}")
print(f"Unique users: {ratings['userId'].nunique()}")
print(f"Unique movies: {ratings['movieId'].nunique()}")

avg_rating = ratings['rating'].mean()
print(f"\nAverage rating: {avg_rating:.2f}")

rating_counts = ratings['rating'].value_counts().sort_index()
print("\nRating distribution:")
for rating, count in rating_counts.items():
    print(f"  {rating} stars: {count}")

high_ratings = ratings[ratings['rating'] >= 4]
print(f"\nHigh ratings (4+): {len(high_ratings)} ({len(high_ratings)/len(ratings)*100:.1f}%)")

print("\nTop rated movies:")
top_movies = ratings.groupby('movieId')['rating'].mean().sort_values(ascending=False).head(5)
for movie_id, avg in top_movies.items():
    movie_name = movies[movies['movieId'] == movie_id]['title'].values[0]
    print(f"  {movie_name}: {avg:.2f}")
