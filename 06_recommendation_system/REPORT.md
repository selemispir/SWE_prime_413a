
# Recommendation System Report

## 1. Introduction

This project implements a movie recommendation system using Python and the MovieLens dataset.

The goal is to understand different recommendation methods, their advantages, limitations, and possible business benefits.

Four recommendation methods were developed:

1. Content-Based Filtering
2. Item-Based Collaborative Filtering
3. Popular Movies Recommendation
4. Genre-Based Recommendation

The project also includes model evaluation and discussion of production problems.

---

# Part I - Recommendation System Implementation

## 2. Dataset

The project uses the MovieLens latest-small dataset.

The dataset contains:

- 9,742 movies
- 100,836 ratings
- 610 users

The main files are:

- `movies.csv`: Movie IDs, titles, and genres
- `ratings.csv`: User IDs, movie IDs, ratings, and timestamps

Python libraries used:

- Pandas
- NumPy
- Scikit-learn

## 3. Recommendation Methods

### 3.1 Content-Based Filtering

Content-based filtering recommends movies with similar features.

In this project, movie genres are used as features.

The system uses CountVectorizer to convert genres into numerical vectors and cosine similarity to compare movies.

Example:

Input: Toy Story

Recommendations:

1. Antz (1998)
2. Toy Story 2 (1999)
3. The Adventures of Rocky and Bullwinkle (2000)
4. The Emperor's New Groove (2000)
5. Monsters, Inc. (2001)

Advantages:

- Easy to understand and implement
- Does not require user rating history
- Can recommend new movies using their genre information

Limitations:

- Uses limited information about movies
- May recommend very similar movies repeatedly
- Does not learn individual user preferences in the current implementation

### 3.2 Item-Based Collaborative Filtering

Collaborative filtering recommends movies based on user rating behavior.

In this project, the system creates a user-item rating matrix and uses cosine similarity to find movies with similar rating patterns.

Example:

Input: Toy Story

Recommendations:

1. Toy Story 2 (1999)
2. Jurassic Park (1993)
3. Independence Day (1996)
4. Star Wars: Episode IV - A New Hope (1977)
5. Forrest Gump (1994)

Advantages:

- Uses real user ratings
- Can find relationships beyond movie genres
- Can provide more personalized recommendations when user history is available

Limitations:

- Requires enough rating data
- New movies may not have enough ratings
- Sparse data can reduce recommendation quality
- Missing ratings are represented as zero in the current implementation

### 3.3 Popular Movies Recommendation

This is a simple baseline recommendation method.

The system calculates average movie ratings and selects movies with at least 50 ratings.

Movies are sorted by average rating.

Example results:

1. The Shawshank Redemption (1994)
2. The Godfather (1972)
3. Fight Club (1999)
4. Cool Hand Luke (1967)
5. Dr. Strangelove (1964)
6. Rear Window (1954)
7. The Godfather: Part II (1974)
8. The Departed (2006)
9. Goodfellas (1990)
10. Casablanca (1942)

Advantages:

- Simple implementation
- Fast calculation
- Works without user profiles
- Useful for new users

Limitations:

- Not personalized
- Popular movies receive more exposure
- Less popular movies may be ignored
- Average ratings do not represent current viewing popularity

### 3.4 Genre-Based Recommendation

This method recommends movies from a genre selected by the user.

The system filters movies by genre and recommends the five highest-rated movies with at least 20 ratings.

Example:

Input: Comedy

Recommendations:

1. The Philadelphia Story (1940)
2. Harold and Maude (1971)
3. Dr. Strangelove (1964)
4. The Princess Bride (1987)
5. Pulp Fiction (1994)

Advantages:

- Simple and easy to explain
- Users can choose their interests
- Does not require personal rating history

Limitations:

- Depends on genre labels
- Does not understand detailed user preferences
- Different users may receive the same recommendations

---

# Part II - Problems, Limitations and Possible Solutions

## 4. Recommendation System Problems

### 4.1 Cold Start Problem

Problem:

New users and new movies have little or no interaction history.

Collaborative filtering cannot provide reliable personalized recommendations without enough data.

Possible solution:

Ask new users to select their favorite genres or movies during registration.

The problem with this solution:

Extra questions may cause users to leave before completing registration.

Discussion and recommendation:

Use a short optional survey.

If the user skips the survey, recommend popular movies until enough interaction data is collected.

### 4.2 Popularity Bias

Problem:

Popular movies receive more recommendations, while less popular movies may be ignored.

This can reduce content discovery.

Possible solution:

Include some less popular but relevant movies in recommendation lists.

The problem with this solution:

Some less popular recommendations may receive fewer clicks.

Discussion and recommendation:

Balance popularity, relevance, and diversity.

Use a mixture of popular movies and personalized recommendations.

### 4.3 Filter Bubble

Problem:

Users may repeatedly receive very similar recommendations.

For example, a user who watches action movies may only receive action movies.

Possible solution:

Add recommendations from different genres.

The problem with this solution:

Some recommendations may not match the user's current interests.

Discussion and recommendation:

Combine personalized recommendations with a small number of new or different movies.

This can help users discover more content.

### 4.4 Privacy Problems

Problem:

Recommendation systems may collect information about user behavior and preferences.

This information must be protected.

Possible solution:

Collect only necessary information, restrict access to user data, and use secure data storage.

The problem with this solution:

Using less information may reduce recommendation quality.

Discussion and recommendation:

Use data minimization, access control, and clear privacy policies.

Users should understand how their information is used.

### 4.5 Data Sparsity

Problem:

Most users rate only a small number of movies.

The user-item rating matrix contains many missing values.

Possible solution:

Combine collaborative filtering with content-based information.

The problem with this solution:

Hybrid systems can be more complex to implement and maintain.

Discussion and recommendation:

Use movie metadata when user ratings are unavailable.

Use collaborative filtering when enough rating history exists.

### 4.6 Ethical Issues

Problem:

Recommendation systems may repeatedly promote harmful, inappropriate, or misleading content.

Recommendations can also create unfair exposure for different content providers.

Possible solution:

Use content filtering, clear recommendation policies, and regular monitoring.

The problem with this solution:

Filtering rules can sometimes remove appropriate content or reduce recommendation diversity.

Discussion and recommendation:

Monitor recommendation quality and fairness.

Provide users with feedback options and improve filtering rules when problems are discovered.

---

## 5. Production Problems

### 5.1 Slow Response Time

Problem:

Large datasets can make similarity calculations slow.

Possible solution:

Precompute similarities and cache recommendation results.

The problem with this solution:

Cached recommendations may become outdated.

Discussion and recommendation:

Update cached results regularly and monitor response time.

### 5.2 Scalability

Problem:

As the number of users and movies increases, the system needs more memory and processing power.

Possible solution:

Use optimized databases, efficient recommendation algorithms, and approximate nearest-neighbor search.

The problem with this solution:

These solutions may increase system complexity and infrastructure costs.

Discussion and recommendation:

Start with a simple architecture and optimize the system as the number of users grows.

### 5.3 Model Drift

Problem:

User interests and movie popularity may change over time.

A recommendation system trained on old data may become less relevant.

Possible solution:

Update the model regularly using recent user interactions.

The problem with this solution:

Frequent updates require additional computing resources.

Discussion and recommendation:

Monitor recommendation performance and update the system when needed.

### 5.4 System Availability

Problem:

A recommendation service may become unavailable because of server or database problems.

Possible solution:

Use monitoring, backups, and a simple fallback recommendation method.

The problem with this solution:

Fallback recommendations may be less personalized.

Discussion and recommendation:

Show popular movies when personalized recommendations are temporarily unavailable.

---

# Part III - Recommendation System Evaluation

## 6. Offline Model Evaluation

The project evaluates recommendation quality using the MovieLens dataset.

The main metrics are:

- Precision@5
- Recall@5
- Coverage
- Response Time

### 6.1 Precision@5

Precision@5 measures how many of the five recommended movies are relevant to the user.

Formula:

Precision@5 = Relevant recommended movies / 5

A higher value means that more recommendations match the user's interests.

### 6.2 Recall@5

Recall@5 measures how many relevant movies are found in the recommendation list.

Formula:

Recall@5 = Relevant recommended movies / All relevant test movies

A higher value means the system finds more relevant movies.

### 6.3 Coverage

Coverage measures how much of the movie catalog is represented in recommendations.

Low coverage means that the system recommends only a small number of available movies.

### 6.4 Response Time

Response time measures how long the system takes to produce a recommendation result.

Low response time is important for a good user experience.

---

## 7. Popular Movies Baseline Evaluation

The Popular Movies method was evaluated using an 80/20 random train-test split.

Movies rated 4 stars or higher were treated as relevant.

The system generated a common list of five popular movies.

Results:

| Metric | Result |
|---|---|
| Precision@5 | 0.0404 |
| Recall@5 | 0.0203 |
| Coverage | 0.000514 |
| Computation Time | 0.0024 seconds |

### Result Analysis

The Popular Movies method achieved low Precision@5 and Recall@5.

This is expected because the method is not personalized.

All users receive the same recommendations, regardless of their individual interests.

The coverage result is also very low because only five movies are recommended from the full movie catalog.

The computation time was very short.

However, this measurement only includes the recommendation calculation and does not represent complete production response time.

### Limitations of the Evaluation

- Only one common top-five list was evaluated.
- Random train-test splitting was used.
- Unrated movies were not treated as positive feedback.
- The evaluation does not measure real user engagement.
- The result may be affected by limited test interactions.

---

## 8. Comparison of Classic Recommender Systems

Content-Based Filtering and Item-Based Collaborative Filtering were compared using the MovieLens dataset.

For each user, earlier ratings were used for training and later ratings were used for testing.

Previously rated movies were excluded from recommendation lists.

The evaluation selected the first 20 test users.

After checking that users had suitable training and test data, 19 users were evaluated.

Movies rated 4 stars or higher were treated as relevant.

### 8.1 Evaluation Results

| Method | Precision@5 |
|---|---|
| Content-Based Filtering | 0.0000 |
| Collaborative Filtering | 0.0842 |

### 8.2 Result Analysis

Collaborative Filtering achieved 8.42% Precision@5.

Content-Based Filtering achieved 0% Precision@5 in this experiment.

Collaborative Filtering performed better in this specific test.

This may be because collaborative filtering uses user rating patterns and can find relationships beyond movie genres.

The content-based system uses only genre information.

Genre information may not be detailed enough to predict which specific movies a user will like.

However, the zero result does not mean that content-based filtering is always ineffective.

The results may be influenced by:

- Small evaluation sample
- Limited movie features
- Only five recommendations per user
- Sparse user rating data
- The evaluation method

### 8.3 Important Evaluation Limitation

The Popular Movies evaluation used a random train-test split.

The comparison of the two classic methods used a chronological split within each user's ratings.

Because the data splitting methods are different, their Precision@5 values cannot be directly compared as a fair ranking of all three methods.

A future experiment should evaluate all methods with the same users, data split, and relevant-item definition.

### 8.4 Possible Improvements

The recommendation system could be improved by:

1. Using movie descriptions and tags
2. Evaluating more users
3. Combining content-based and collaborative filtering
4. Improving the handling of missing ratings
5. Adding diversity to recommendation results
6. Using the same evaluation setup for all methods
7. Calculating Recall@5 and coverage for all methods

---

## 9. Business Metrics

A recommendation system should not only provide good ML results but also improve business performance.

A movie streaming service may monitor the following metrics.

### 9.1 Click-Through Rate (CTR)

CTR measures how often users click on recommended movies.

Formula:

CTR = Recommendation Clicks / Recommendation Impressions

A higher CTR may indicate that recommendations attract user interest.

### 9.2 Conversion Rate

Conversion Rate measures how many users complete a desired action after interacting with recommendations.

For a movie streaming service, the action could be starting a recommended movie.

### 9.3 Watch Time

Watch Time measures how long users spend watching movies.

Relevant recommendations may increase watch time.

### 9.4 Retention Rate

Retention Rate measures how many users return to the service.

Good recommendations may help users continue using the platform.

### 9.5 Recommendation Diversity

Diversity measures how different the recommended movies are from each other.

Higher diversity can help users discover new content.

### 9.6 Revenue

A recommendation system may help increase revenue by improving user engagement, subscriptions, or purchases.

However, increased revenue is not guaranteed.

---

## 10. Monitoring in Production

If the recommendation system were deployed in a real streaming service, the following information should be monitored:

Technical metrics:

- Response time
- Error rate
- CPU and memory usage
- System availability
- Number of recommendation requests

Machine learning metrics:

- Precision@K
- Recall@K
- Coverage
- Diversity
- Changes in recommendation quality

Business metrics:

- Click-through rate
- Conversion rate
- Watch time
- Retention rate
- Revenue

The system should also monitor privacy, unfair exposure, and inappropriate recommendations.

Business metrics were not measured in this project because it does not have a real production service or active users.

---

## 11. Expected Business Impact

A recommendation system may help a streaming service:

- Improve movie discovery
- Increase user engagement
- Increase watch time
- Improve customer satisfaction
- Increase user retention
- Support subscription growth

However, the actual results may be different from the expected results.

For example, users may click on more recommendations without watching movies for longer.

A system may also increase short-term engagement while reducing recommendation diversity.

To measure the real business impact, a production service should perform A/B testing.

One group of users could receive recommendations from the new system.

Another group could receive recommendations from the existing baseline system.

The business could compare their behavior and determine whether the new system creates measurable improvements.

---

## 12. Future Improvements

Possible improvements to this project include:

1. Implementing a hybrid recommendation system
2. Adding more movie features such as descriptions and tags
3. Improving user personalization
4. Using larger evaluation samples
5. Comparing all four methods under the same test conditions
6. Calculating more ML metrics
7. Building a web interface
8. Creating an API for recommendation requests
9. Implementing caching for faster responses
10. Monitoring real user feedback

---

## 13. Conclusion

In this project, four movie recommendation approaches were implemented using Python and the MovieLens dataset.

Content-Based Filtering recommends movies using genre similarity.

Item-Based Collaborative Filtering recommends movies using user rating patterns.

Popular Movies and Genre-Based Recommendations provide simple baseline methods.

The evaluation showed that Collaborative Filtering performed better than Content-Based Filtering in the selected experiment.

Collaborative Filtering achieved 0.0842 Precision@5, while Content-Based Filtering achieved 0.0000.

The Popular Movies baseline achieved 0.0404 Precision@5 and 0.0203 Recall@5 in a separate experiment.

These results demonstrate the importance of choosing suitable recommendation methods and evaluation strategies.

The project also examined cold start, popularity bias, privacy, data sparsity, production performance, and business metrics.

In the future, the system could be improved using hybrid methods, additional movie information, and more comprehensive evaluation.
