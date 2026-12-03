
import csv
import json
import random
from collections import defaultdict, Counter
from pathlib import Path

import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


# Settings
random.seed(42)
torch.manual_seed(42)

EPOCHS = 2
EMBEDDING_SIZE = 32
TOP_K = 10

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parents[1]

DATA_DIR = (
    PROJECT_DIR
    / "Task_1"
    / "Part_2_RecSys"
    / "06_recommendation_system"
    / "ml-latest-small"
)


# Two-Tower model
class TwoTowerModel(nn.Module):
    def __init__(self, num_users, num_movies):
        super().__init__()

        self.user_tower = nn.Embedding(
            num_users, EMBEDDING_SIZE
        )

        self.movie_tower = nn.Embedding(
            num_movies, EMBEDDING_SIZE
        )

        nn.init.normal_(
            self.user_tower.weight, std=0.05
        )
        nn.init.normal_(
            self.movie_tower.weight, std=0.05
        )

    def forward(self, users, movies):
        user_vectors = self.user_tower(users)
        movie_vectors = self.movie_tower(movies)

        scores = (
            user_vectors * movie_vectors
        ).sum(dim=1)

        return scores


def load_data():
    print("Loading MovieLens dataset...")

    with open(
        DATA_DIR / "movies.csv",
        encoding="utf-8"
    ) as file:
        movie_ids = sorted(
            int(row["movieId"])
            for row in csv.DictReader(file)
        )

    with open(
        DATA_DIR / "ratings.csv",
        encoding="utf-8"
    ) as file:
        ratings = list(csv.DictReader(file))

    user_ids = sorted({
        int(row["userId"]) for row in ratings
    })

    user_map = {
        user_id: i
        for i, user_id in enumerate(user_ids)
    }

    movie_map = {
        movie_id: i
        for i, movie_id in enumerate(movie_ids)
    }

    positives = defaultdict(list)
    seen_movies = defaultdict(set)

    for row in ratings:
        user = user_map[int(row["userId"])]
        movie = movie_map[int(row["movieId"])]
        rating = float(row["rating"])

        seen_movies[user].add(movie)

        if rating >= 4.0:
            positives[user].append(movie)

    print("Users:", len(user_ids))
    print("Movies:", len(movie_ids))
    print("Ratings:", len(ratings))

    return (
        user_ids, movie_ids,
        positives, seen_movies
    )


def split_data(positives):
    train = defaultdict(list)
    test = {}

    for user, movies in positives.items():
        # Require enough positive feedback
        if len(movies) < 5:
            continue

        shuffled = movies.copy()
        random.shuffle(shuffled)

        test[user] = shuffled[0]
        train[user] = shuffled[1:]

    return train, test


def create_training_data(
    train, seen_movies, num_movies
):
    users = []
    movies = []
    labels = []

    for user, positive_movies in train.items():
        for movie in positive_movies:
            # Positive example
            users.append(user)
            movies.append(movie)
            labels.append(1.0)

            # Sample an unseen movie as a negative
            negative = random.randrange(num_movies)

            while negative in seen_movies[user]:
                negative = random.randrange(num_movies)

            users.append(user)
            movies.append(negative)
            labels.append(0.0)

    return TensorDataset(
        torch.tensor(users, dtype=torch.long),
        torch.tensor(movies, dtype=torch.long),
        torch.tensor(labels, dtype=torch.float32)
    )


def train_model(
    model, train, seen_movies, num_movies
):
    optimizer = torch.optim.Adam(
        model.parameters(), lr=0.01
    )

    loss_function = nn.BCEWithLogitsLoss()

    print("\nTraining Two-Tower model...")

    model.train()

    for epoch in range(EPOCHS):
        dataset = create_training_data(
            train, seen_movies, num_movies
        )

        loader = DataLoader(
            dataset,
            batch_size=1024,
            shuffle=True
        )

        total_loss = 0

        for users, movies, labels in loader:
            optimizer.zero_grad()

            predictions = model(users, movies)
            loss = loss_function(predictions, labels)

            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        average_loss = total_loss / len(loader)

        print(
            f"Epoch {epoch + 1}/{EPOCHS} "
            f"- Loss: {average_loss:.4f}"
        )


def evaluate(model, train, test, seen_movies,
             num_movies):

    print("\nEvaluating Recall@10...")

    model.eval()

    popularity = Counter()

    for movies in train.values():
        popularity.update(movies)

    popularity_scores = torch.tensor([
        popularity[movie]
        for movie in range(num_movies)
    ], dtype=torch.float32)

    model_hits = 0
    popularity_hits = 0

    with torch.no_grad():
        movie_vectors = model.movie_tower.weight

        for user, target_movie in test.items():
            user_vector = model.user_tower(
                torch.tensor(user)
            )

            scores = movie_vectors @ user_vector
            scores = scores.clone()

            baseline = popularity_scores.clone()

            # Remove already rated movies,
            # except the held-out test movie.
            excluded = seen_movies[user] - {
                target_movie
            }

            excluded = list(excluded)

            scores[excluded] = float("-inf")
            baseline[excluded] = float("-inf")

            top_movies = torch.topk(
                scores, TOP_K
            ).indices.tolist()

            top_popular = torch.topk(
                baseline, TOP_K
            ).indices.tolist()

            if target_movie in top_movies:
                model_hits += 1

            if target_movie in top_popular:
                popularity_hits += 1

    total = len(test)

    return {
        "test_users": total,
        "two_tower_recall_at_10": round(
            model_hits / total, 4
        ),
        "popularity_recall_at_10": round(
            popularity_hits / total, 4
        )
    }


def main():
    (
        user_ids, movie_ids,
        positives, seen_movies
    ) = load_data()

    train, test = split_data(positives)

    print("Training users:", len(train))
    print("Test users:", len(test))

    model = TwoTowerModel(
        len(user_ids), len(movie_ids)
    )

    train_model(
        model, train, seen_movies, len(movie_ids)
    )

    results = evaluate(
        model, train, test,
        seen_movies, len(movie_ids)
    )

    print("\n--- Results ---")

    for key, value in results.items():
        print(f"{key}: {value}")

    output_file = BASE_DIR / "results.json"

    output_file.write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )

    print("\nResults saved to results.json")


if __name__ == "__main__":
    main()
