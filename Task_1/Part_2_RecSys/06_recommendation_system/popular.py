
import pandas as pd

# Load datasets
movies = pd.read_csv("Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/movies.csv")
ratings = pd.read_csv("Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/ratings.csv")

# Calculate average rating and number of ratings
popular = ratings.groupby("movieId")["rating"].agg(
    ["mean", "count"]
).reset_index()

# Only movies with at least 50 ratings
popular = popular[popular["count"] >= 50]

# Sort by average rating
popular = popular.sort_values(
    "mean", ascending=False
).head(10)

# Add movie titles
popular = popular.merge(movies, on="movieId")

print("Top 10 Popular Movies:")

for title in popular["title"]:
    print(title)
