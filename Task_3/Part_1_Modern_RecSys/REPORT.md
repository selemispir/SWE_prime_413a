# Task 3 — Part 1: Modern Recommendation System

## 1. Introduction

The goal of this project is to implement and evaluate a modern recommendation system.

I selected a movie recommendation system because I already worked with MovieLens data in Task 1.

In Task 1, I implemented classical recommendation approaches. For Task 3, I implemented a Two-Tower recommendation model using PyTorch.

## 2. Dataset

The project uses the MovieLens Latest Small dataset.

Dataset information:

| Property | Value |
|---|---:|
| Users | 610 |
| Movies | 9,742 |
| Ratings | 100,836 |
| Test users | 603 |

The dataset contains user IDs, movie IDs, ratings, movie titles, and genres.

For this implementation, ratings of 4.0 or higher were treated as positive interactions.

## 3. Classical Recommendation Approaches

In Task 1, I implemented:

1. Content-Based Filtering
2. Item-Based Collaborative Filtering
3. Popularity-Based Recommendations
4. Genre-Based Recommendations

These approaches provide a foundation for understanding recommendation systems.

The original implementations are available in:

`Task_1/Part_2_RecSys/06_recommendation_system/`

## 4. Modern Approach: Two-Tower Model

I selected a Two-Tower architecture.

The model contains two separate embedding layers:

- User Tower: represents each user as a vector.
- Movie Tower: represents each movie as a vector.

The system calculates a similarity score using the dot product between these vectors.

Movies with higher predicted scores can be recommended to the user.

### Why Two-Tower?

Two-Tower models are useful for learning relationships between users and items.

The architecture can also support efficient candidate retrieval in larger recommendation systems.

My implementation is a simplified educational version based on user and movie IDs. It does not use advanced user profiles or movie content features.

## 5. Technologies

- Python
- PyTorch
- MovieLens Dataset
- CSV and JSON
- Git and GitHub

## 6. Implementation

The main program is:

`two_tower.py`

The model uses:

- User embeddings
- Movie embeddings
- Embedding size: 32
- Adam optimizer
- Binary Cross-Entropy with Logits loss
- Two training epochs
- Negative sampling

One positive interaction was held out for testing for each eligible user.

The model was trained using positive interactions and sampled negative examples.

## 7. Training Results

| Epoch | Training Loss |
|---|---:|
| 1 | 0.6387 |
| 2 | 0.4020 |

The training loss decreased during the two epochs.

This indicates better fitting of the training samples but does not independently prove improved recommendation quality.

## 8. Evaluation

I evaluated the model using Recall@10.

Recall@10 measures whether the held-out relevant item appears among the top 10 recommended items.

I compared the Two-Tower model with a simple Popularity-Based Baseline.

### Results

| Model | Recall@10 |
|---|---:|
| Two-Tower | 0.1061 |
| Popularity Baseline | 0.0995 |

The Two-Tower model achieved a slightly higher Recall@10.

The difference was 0.0066, equivalent to 0.66 percentage points.

The evaluation was performed on 603 users.

### Evaluation Limitations

This experiment uses only one randomly generated train/test split and a small number of training epochs.

Negative sampling treats unrated movies as negative examples, although some of these movies may actually be relevant.

The current negative sampling also uses the full set of observed ratings to avoid sampling rated items, including held-out interactions. This should be improved to avoid test-information leakage.

Therefore, the results should be treated as an initial experiment, not evidence that Two-Tower is always better than popularity-based recommendations.

Further experiments should include repeated splits, additional baselines, and larger evaluation datasets.

## 9. Recommendation System Challenges

### Cold Start

New users and new movies have little or no interaction history.

Possible solution: Recommend popular movies or collect initial genre preferences.

Drawback: Initial recommendations may not be sufficiently personalized.

### Data Sparsity

Many users rate only a small fraction of available movies.

Possible solution: Use movie genres, descriptions, or additional content features.

Drawback: Collecting and processing extra features increases complexity.

### Popularity Bias

Popular movies may receive more recommendations, reducing exposure for less popular items.

Possible solution: Add diversity or popularity-aware ranking.

Drawback: This may reduce short-term engagement for some users.

### Ethical Issues

Recommendation systems can reinforce narrow preferences or create feedback loops.

Possible solution: Monitor recommendation diversity and fairness.

Drawback: Measuring fairness and relevance requires careful decisions and additional evaluation.

## 10. Production Challenges

### High Latency

A large number of users and movies can increase response times.

Possible solution: Precompute movie embeddings and use approximate nearest-neighbor search.

Drawback: Additional infrastructure and index updates are required.

### Model Updates

User preferences and available movies change over time.

Possible solution: Retrain the model periodically.

Drawback: Retraining requires computing resources and a reliable update process.

### Scalability

A production system may contain millions of users and items.

Possible solution: Separate candidate retrieval from ranking and use scalable serving infrastructure.

Drawback: This introduces additional architectural complexity.

## 11. Monitoring and Metrics

### Machine Learning Metrics

Useful offline metrics include:

- Recall@K
- Precision@K
- NDCG@K
- Catalog coverage
- Recommendation diversity

In this experiment, Recall@10 was calculated.

### Business Metrics

A production movie service could monitor:

- Click-through rate (CTR)
- Movie watch time
- User retention
- Recommendation engagement
- Subscription conversion

These business metrics were not measured in this local experiment.

### Infrastructure Metrics

A production system should monitor:

- API response time
- Request throughput
- Error rate
- Memory usage
- CPU and GPU utilization

These metrics would help identify performance problems after deployment.

## 12. Possible Improvements

Future improvements include:

1. Adding movie genres to the Movie Tower.
2. Adding user profile features.
3. Evaluating with more training epochs.
4. Testing different embedding sizes.
5. Using a stricter train/test split without evaluation leakage.
6. Comparing results across multiple random seeds.
7. Measuring Precision@K and NDCG@K.
8. Testing recommendation diversity and coverage.
9. Evaluating inference latency.

## 13. Repository

GitHub repository:

https://github.com/selemispir/SWE_prime_413a

Modern recommendation system:

`Task_3/Part_1_Modern_RecSys/`

## 14. Conclusion

In this assignment, I implemented a simplified modern Two-Tower recommendation system with PyTorch.

The model learned user and movie embeddings using the MovieLens dataset.

I compared the model against a popularity-based baseline.

The Two-Tower model achieved a Recall@10 of 0.1061, compared with 0.0995 for the popularity baseline.

The project demonstrates the basic principles of modern embedding-based recommendation systems while also highlighting limitations related to cold start, evaluation reliability, data sparsity, and production deployment.