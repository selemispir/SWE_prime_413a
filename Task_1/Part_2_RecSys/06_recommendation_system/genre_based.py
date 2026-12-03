
import pandas as pd

# Load datasets
movies = pd.read_csv("Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/movies.csv")
ratings = pd.read_csv("Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/ratings.csv")

# Calculate average ratings
movie_ratings = ratings.groupby("movieId")["rating"].agg(
    ["mean", "count"]
).reset_index()

# Combine movie names and ratings
data = movies.merge(movie_ratings, on="movieId")

# Ask the user for a genre
genre = input("Enter a movie genre: ")

# Find movies with the selected genre
selected = data[
    data["genres"].str.split("|").apply(
        lambda genres: genre.lower() in [g.lower() for g in genres]
    )
]

# Select movies with at least 20 ratings
selected = selected[selected["count"] >= 20]

# Sort by rating
selected = selected.sort_values(
    "mean", ascending=False
).head(5)

print("\nRecommended movies:")

if selected.empty:
    print("No movies found.")
else:
    for title in selected["title"]:
        print(title)
