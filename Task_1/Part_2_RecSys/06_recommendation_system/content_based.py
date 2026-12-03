
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load movie dataset
movies = pd.read_csv(
    "Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/movies.csv"
)

# Convert movie genres into numbers
movies["genres"] = movies["genres"].fillna("")
vectorizer = CountVectorizer(token_pattern=r"[^|]+")
genre_vectors = vectorizer.fit_transform(movies["genres"])

# Calculate similarities
similarity = cosine_similarity(genre_vectors)

# Ask the user for a movie
movie_name = input("Enter a movie name: ")

# Find the movie
matches = movies[
    movies["title"].str.contains(movie_name, case=False, regex=False, na=False)
]

if matches.empty:
    print("Movie not found.")
else:
    movie_index = matches.index[0]

    # Find the most similar movies
    scores = list(enumerate(similarity[movie_index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("\nRecommended movies:")

    count = 0

    for index, score in scores:
        if index != movie_index:
            print(movies.iloc[index]["title"])
            count += 1

        if count == 5:
            break
