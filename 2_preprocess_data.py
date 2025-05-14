"""
Load and preprocess the toy dataset.
Handle missing values and standardize ratings.
"""

import pandas as pd

print("Loading toy dataset...")
ratings = pd.read_csv('toy_data.csv', index_col=0)

print("Original ratings:")
print(ratings)

print("\nFilling NaN with zeros...")
ratings = ratings.fillna(0)
print(ratings)

def standardize(row):
    mean_val = row.mean()
    std_val = row.std()
    if std_val == 0:
        return row - mean_val
    return (row - mean_val) / std_val

print("\nStandardizing ratings...")
ratings_std = ratings.apply(standardize, axis=1)
print("Standardized ratings:")
print(ratings_std)
