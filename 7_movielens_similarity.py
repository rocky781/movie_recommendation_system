"""
Build item similarity matrix for MovieLens using Pearson correlation.
"""

import pandas as pd
import numpy as np

print("Loading user-item matrix...")
user_movie = pd.read_csv('user_item_matrix.csv', index_col=0)

print("Filling NaN with zeros...")
user_movie = user_movie.fillna(0)

print(f"Matrix shape: {user_movie.shape}")

print("Calculating Pearson correlation...")
item_similarity = user_movie.corr(method='pearson')

print(f"\nSimilarity matrix shape: {item_similarity.shape}")
print("\nSample similarities:")
print(item_similarity.iloc[:5, :5].round(3))

item_similarity.to_csv('movielens_similarity.csv')
print("\nMovieLens similarity matrix saved!")
