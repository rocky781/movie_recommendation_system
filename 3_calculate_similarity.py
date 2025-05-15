"""
Calculate item similarity using cosine similarity.
Item-to-item collaborative filtering approach.
"""

import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

print("Loading data...")
ratings = pd.read_csv('toy_data.csv', index_col=0).fillna(0)

def standardize(row):
    mean_val = row.mean()
    std_val = row.std()
    if std_val == 0:
        return row - mean_val
    return (row - mean_val) / std_val

ratings_std = ratings.apply(standardize, axis=1)

print("Calculating item similarity matrix...")
item_similarity = cosine_similarity(ratings_std.T)
item_similarity_df = pd.DataFrame(
    item_similarity,
    index=ratings.columns,
    columns=ratings.columns
)

print("\nItem Similarity Matrix:")
print(item_similarity_df.round(3))

item_similarity_df.to_csv('item_similarity.csv')
print("\nSimilarity matrix saved!")
