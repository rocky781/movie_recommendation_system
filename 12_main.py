"""
Main entry point for movie recommendation system.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils import load_data, predict_rating

def main():
    print("=" * 50)
    print("MOVIE RECOMMENDATION SYSTEM")
    print("=" * 50)
    
    ratings, similarity = load_data()
    
    print("\nLoaded data:")
    print(f"- Movies: {len(ratings)}")
    print(f"- Similarity matrix: {similarity.shape}")
    
    print("\nExample: Predicting rating for new user...")
    user_ratings = [('Action 1', 5), ('Action 2', 4)]
    
    print("\nUser preferences:")
    for movie, rating in user_ratings:
        print(f"- {movie}: {rating}")
    
    print("\nRecommendation system ready!")

if __name__ == "__main__":
    main()
