"""
Recommend movies for a new user in MovieLens.
"""

import pandas as pd

def recommend_movies(user_ratings, similarity_matrix, movies_df):
    similar_scores = pd.DataFrame()
    
    for movie_id, rating in user_ratings:
        if movie_id in similarity_matrix.columns:
            score = similarity_matrix[movie_id] * (rating - 2.5)
            similar_scores = similar_scores.append(score, ignore_index=True)
    
    recommendations = similar_scores.sum().sort_values(ascending=False)
    return recommendations

print("Loading similarity matrix...")
similarity = pd.read_csv('movielens_similarity.csv', index_col=0)
movies = pd.read_csv('movies.csv')

print("\nCreating test user preferences...")
test_user_ratings = [(1, 5), (5, 4), (3, 1)]

movie_names = {row['movieId']: row['title'] for _, row in movies.iterrows()}
print("User likes: MovieID 1 (5), MovieID 5 (4)")
print("User dislikes: MovieID 3 (1)")

recommendations = recommend_movies(test_user_ratings, similarity, movies)

print("\nTop 10 Movie Recommendations:")
count = 0
for movie_id, score in recommendations.items():
    if movie_id in movie_names and movie_id not in [1, 5, 3]:
        print(f"  {movie_names[movie_id]}: {score:.3f}")
        count += 1
        if count >= 10:
            break
