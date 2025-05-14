"""
Create toy dataset for movie recommendations.
Understanding collaborative filtering with simple data.
"""

import pandas as pd

data = {
    'Movie': ['Action 1', 'Action 2', 'Action 3', 'Romantic 1', 'Romantic 2', 'Romantic 3'],
    'User 1': [5, 4, 3, 1, 0, 0],
    'User 2': [3, 2, 1, 5, 4, 0],
    'User 3': [4, 3, 2, 1, 0, 0],
    'User 4': [2, 1, 0, 3, 4, 5],
    'User 5': [0, 0, 0, 4, 5, 4]
}

ratings = pd.DataFrame(data)
ratings.set_index('Movie', inplace=True)

print("Toy Movie Ratings Dataset:")
print(ratings)

ratings.to_csv('toy_data.csv')
print("\nDataset saved to toy_data.csv")
