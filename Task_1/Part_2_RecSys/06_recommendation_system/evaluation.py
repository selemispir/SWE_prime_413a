
import pandas as pd
from sklearn.model_selection import train_test_split
import time

# Load datasets
ratings = pd.read_csv(
    "Task_1/Part_2_RecSys/06_recommendation_system/ml-latest-small/ratings.csv"
)

# Split ratings into train and test data
train, test = train_test_split(
    ratings,
    test_size=0.2,
    random_state=42
)

# Start timer
start = time.time()

# Calculate popular movies using training data
popular = train.groupby("movieId")["rating"].agg(
    ["mean", "count"]
).reset_index()

popular = popular[popular["count"] >= 50]
popular = popular.sort_values(
    "mean", ascending=False
)

recommended = popular.head(5)["movieId"].tolist()

response_time = time.time() - start

# Evaluate recommendations
precisions = []
recalls = []

for user_id in test["userId"].unique():
    user_test = test[test["userId"] == user_id]

    relevant = set(
        user_test[user_test["rating"] >= 4]["movieId"]
    )

    if len(relevant) == 0:
        continue

    hits = len(set(recommended) & relevant)

    precision = hits / 5
    recall = hits / len(relevant)

    precisions.append(precision)
    recalls.append(recall)

print("Precision@5:", round(sum(precisions) / len(precisions), 4))
print("Recall@5:", round(sum(recalls) / len(recalls), 4))
print("Coverage:", len(recommended) / ratings["movieId"].nunique())
print("Response Time:", round(response_time, 4), "seconds")
