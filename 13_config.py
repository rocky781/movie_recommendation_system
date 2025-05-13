"""
Configuration file for recommendation system.
"""

CONFIG = {
    'min_rating': 1,
    'max_rating': 5,
    'default_rating': 2.5,
    'similarity_threshold': 0.1,
    'top_n_recommendations': 10,
    'standardization': True,
    'use_pearson': True,
    'min_ratings_per_movie': 10,
    'test_size': 0.2
}

DATA_FILES = {
    'toy': 'toy_dataset.csv',
    'movies': 'movies.csv',
    'ratings': 'ratings.csv',
    'links': 'links.csv',
    'tags': 'tags.csv'
}

SIMILARITY_METHODS = ['pearson', 'cosine', 'kendall']
DEFAULT_SIMILARITY = 'pearson'
