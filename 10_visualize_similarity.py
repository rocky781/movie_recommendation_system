"""
Visualize similarity matrix as heatmap.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Loading similarity matrix...")
similarity = pd.read_csv('item_similarity.csv', index_col=0)

plt.figure(figsize=(10, 8))
sns.heatmap(similarity, annot=True, cmap='coolwarm', center=0)
plt.title('Movie Similarity Matrix')
plt.tight_layout()
plt.savefig('similarity_heatmap.png', dpi=100)
plt.close()

print("Heatmap saved to similarity_heatmap.png")
