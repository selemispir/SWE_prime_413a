
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
path = "Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/"

movies = pd.read_csv(path + "movies.csv")
ratings = pd.read_csv(path + "ratings.csv")

# Split each user's ratings by time
ratings = ratings.sort_values(["userId", "timestamp"])
ratings["order"] = ratings.groupby("userId").cumcount()
ratings["total"] = ratings.groupby("userId")["userId"].transform("size")

train = ratings[ratings["order"] < ratings["total"] * 0.8]
test = ratings[ratings["order"] >= ratings["total"] * 0.8]

# Create genre features
genres = movies["genres"].str.get_dummies(sep="|")
genres.index = movies["movieId"]

# Create user rating matrix
table = train.pivot_table(
    index="movieId",
    columns="userId",
    values="rating"
).fillna(0)

# Test 20 users
users = test["userId"].unique()[:20]

content_scores = []
collab_scores = []

for user in users:
    history = train[train["userId"] == user]

    liked = history[history["rating"] >= 4]["movieId"].tolist()
    seen = set(history["movieId"])

    relevant = set(
        test[(test["userId"] == user) &
             (test["rating"] >= 4)]["movieId"]
    )

    if not liked or not relevant:
        continue

    # Content-based recommendations
    profile = genres.loc[liked].mean(axis=0).values.reshape(1, -1)

    scores = cosine_similarity(profile, genres)[0]
    content = pd.Series(scores, index=genres.index)
    content = content.drop(index=list(seen), errors="ignore")
    content_top5 = content.nlargest(5).index

    # Collaborative recommendations
    liked_in_table = [m for m in liked if m in table.index]

    if not liked_in_table:
        continue

    scores = cosine_similarity(
        table.loc[liked_in_table],
        table
    ).mean(axis=0)

    collab = pd.Series(scores, index=table.index)
    collab = collab.drop(index=list(seen), errors="ignore")
    collab_top5 = collab.nlargest(5).index

    # Calculate Precision@5
    content_hits = len(set(content_top5) & relevant)
    collab_hits = len(set(collab_top5) & relevant)

    content_scores.append(content_hits / 5)
    collab_scores.append(collab_hits / 5)

print("Users evaluated:", len(content_scores))

if content_scores:
    print("Content-Based Precision@5:",
          round(np.mean(content_scores), 4))
    print("Collaborative Precision@5:",
          round(np.mean(collab_scores), 4))
else:
    print("No users available for evaluation.")
