
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
movies = pd.read_csv("Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/movies.csv")
ratings = pd.read_csv("Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/ratings.csv")

# Create user-movie rating table
rating_table = ratings.pivot_table(
    index="movieId",
    columns="userId",
    values="rating"
)

# Replace missing ratings with zero
rating_table = rating_table.fillna(0)

# Ask for a movie
movie_name = input("Enter a movie name: ")

matches = movies[
    movies["title"].str.contains(movie_name, case=False, regex=False, na=False)
]

if matches.empty:
    print("Movie not found.")
else:
    movie_id = matches.iloc[0]["movieId"]

    if movie_id not in rating_table.index:
        print("No ratings found for this movie.")
    else:
        # Calculate similarity with other movies
        selected_movie = rating_table.loc[[movie_id]]
        scores = cosine_similarity(selected_movie, rating_table)[0]

        recommendations = pd.DataFrame({
            "movieId": rating_table.index,
            "similarity": scores
        })

        recommendations = recommendations[
            recommendations["movieId"] != movie_id
        ]

        recommendations = recommendations.sort_values(
            "similarity", ascending=False
        ).head(5)

        recommendations = recommendations.merge(
            movies, on="movieId"
        )

        print("\nRecommended movies:")

        for title in recommendations["title"]:
            print(title)
