
# Movie Recommendation System

This project implements four movie recommendation
methods using Python and the MovieLens dataset.

## Methods

1. Content-Based Filtering
2. Item-Based Collaborative Filtering
3. Popular Movies Recommendation
4. Genre-Based Recommendation

## Dataset

MovieLens latest-small dataset.

Source:
https://grouplens.org/datasets/movielens/latest/

Main files:
- movies.csv
- ratings.csv

## Libraries

- Python
- Pandas
- NumPy
- Scikit-learn

## Installation

Install the required libraries:

```bash
python -m pip install pandas numpy scikit-learn
```

Download the MovieLens latest-small dataset
and extract it into:

`06_recommendation_system/ml-latest-small/`

## Run the Programs

Run these commands from the repository root.

### Content-Based Filtering

```bash
python 06_recommendation_system/content_based.py
```

### Collaborative Filtering

```bash
python 06_recommendation_system/collaborative.py
```

### Popular Movies

```bash
python 06_recommendation_system/popular.py
```

### Genre-Based Recommendation

```bash
python 06_recommendation_system/genre_based.py
```

## Evaluation

Popularity baseline:

```bash
python 06_recommendation_system/evaluation.py
```

Classic methods comparison:

```bash
python 06_recommendation_system/compare_models.py
```

## Results

Popularity baseline:

- Precision@5: 0.0404
- Recall@5: 0.0203
- Coverage: 0.000514
- Computation time: 0.0024 seconds

Classic methods comparison (19 users):

- Content-Based Precision@5: 0.0000
- Collaborative Precision@5: 0.0842

These are offline test results and do not
represent actual production performance.

## Report

See REPORT.md for:
- Recommendation methods
- Problems and limitations
- Possible solutions
- Production challenges
- ML metrics
- Business metrics
- Future improvements
