"""
Get movie recommendations for a user.
Based on item similarity and user ratings.
"""

import pandas as pd

def get_similar_movies(movie_name, rating, item_similarity):
    similar_score = item_similarity[movie_name] * (rating - 2.5)
    return similar_score

print("Loading similarity matrix...")
item_similarity = pd.read_csv('item_similarity.csv', index_col=0)

print("\nTesting: Action Lover user preferences:")
action_lover = [('Action 1', 5), ('Action 2', 4), ('Romantic 1', 1)]

similar_movies = pd.DataFrame()
for movie, rating in action_lover:
    similar_movies = similar_movies.append(
        get_similar_movies(movie, rating, item_similarity),
        ignore_index=True
    )

print("\nRecommendations for Action Lover:")
recommendations = similar_movies.sum().sort_values(ascending=False)
print(recommendations)
