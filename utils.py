"""
Utility functions for recommendation system.
"""

import pandas as pd
import numpy as np
import os

def load_data():
    """Load all data files."""
    ratings = pd.read_csv('toy_dataset.csv', index_col=0)
    similarity = pd.read_csv('similarity_matrix.csv', index_col=0) if os.path.exists('similarity_matrix.csv') else None
    
    if similarity is None:
        ratings_df = pd.read_csv('ratings.csv')
        movies_df = pd.read_csv('movies.csv')
        return ratings_df, movies_df
    
    return ratings, similarity

def predict_rating(user_ratings, movie_id, similarity):
    """Predict rating for a movie."""
    if movie_id not in similarity.columns:
        return 0
    
    numerator = 0
    denominator = 0
    
    for rated_movie, rating in user_ratings:
        if rated_movie in similarity.columns:
            sim = similarity.loc[movie_id, rated_movie]
            numerator += sim * (rating - 2.5)
            denominator += abs(sim)
    
    if denominator == 0:
        return 2.5
    
    return 2.5 + numerator / denominator

print("Utility functions defined!")
