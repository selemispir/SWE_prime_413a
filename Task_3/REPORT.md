# Task 3 — Part 2: Machine Learning API and Automated Testing

## 1. Introduction

The purpose of this assignment is to develop an API for a previously implemented machine learning model, create automated tests, and configure continuous integration using GitHub Actions.

I selected the sentiment analysis model from Task 1.

## 2. Selected Model

The application uses the following pretrained model:

`distilbert/distilbert-base-uncased-finetuned-sst-2-english`

The model classifies English text into two categories:

- POSITIVE
- NEGATIVE

The model also returns a confidence score.

No additional model training was required.

## 3. Technologies

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| FastAPI | REST API development |
| Uvicorn | ASGI web server |
| Pydantic | Request and response validation |
| Hugging Face Transformers | Sentiment analysis |
| PyTorch | Model inference |
| PyTest | Automated testing |
| HTTPX | HTTP testing |
| GitHub Actions | Continuous integration |
| Swagger UI | Interactive API documentation |

## 4. API Architecture

The application follows this workflow:

1. The client sends an HTTP request.
2. FastAPI receives the request.
3. Pydantic validates the input.
4. DistilBERT analyzes the text.
5. The prediction is converted into a JSON response.
6. The API returns the result to the client.

The model is loaded when the first prediction is requested. The classifier is cached for reuse in subsequent requests.

## 5. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Application information |
| GET | /health | Application status |
| POST | /predict | Sentiment prediction |
| GET | /docs | Swagger documentation |

## 6. Input Validation

The API validates incoming requests using Pydantic.

The following inputs are rejected:

- Empty text
- Whitespace-only text
- Missing text
- Text longer than 2,000 characters

Invalid requests return HTTP status code 422.

Long token sequences are truncated according to the model's supported input length.

## 7. Running the Application

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the API:

```bash
python -m uvicorn app:app --reload
```

Open the interactive documentation:

http://127.0.0.1:8000/docs

## 8. Manual API Testing

The API was tested using Swagger UI with the real DistilBERT model.

Request:

```json
{
    "text": "I love this movie!"
}
```

Actual response:

```json
{
    "text": "I love this movie!",
    "sentiment": "POSITIVE",
    "confidence": 99.99
}
```

HTTP status code: 200 OK.

The model successfully classified the input as positive.

The confidence score represents the model's confidence in its prediction, not its overall classification accuracy.

## 9. Automated Testing

Automated tests were implemented using PyTest and FastAPI TestClient.

The test file is:

`tests/test_api.py`

| Test | Result |
|---|---|
| Home endpoint | PASSED |
| Health endpoint | PASSED |
| Positive prediction | PASSED |
| Negative prediction | PASSED |
| Empty text | PASSED |
| Whitespace-only text | PASSED |
| Missing text | PASSED |
| Excessively long text | PASSED |

### Test Results

- Total tests: 8
- Passed tests: 8
- Failed tests: 0
- Test execution time: 0.16 seconds

The prediction tests use mocked model responses. This allows the API behavior to be tested without downloading or loading the model.

Real model inference was tested separately using Swagger UI.

## 10. Continuous Integration

GitHub Actions was configured to automatically execute the API tests.

Workflow file:

`.github/workflows/api-tests.yml`

The workflow:

1. Checks out the repository.
2. Configures Python 3.13.
3. Installs the testing dependencies.
4. Executes the PyTest test suite.

The workflow is configured to run on pushes and pull requests targeting the main branch.

Manual execution is also supported.

The first remote workflow execution will be verified after pushing the project to GitHub.

## 11. Metrics

The following metrics were recorded during local testing:

| Metric | Result |
|---|---:|
| Automated tests passed | 8/8 |
| Test pass rate | 100% |
| Test execution time | 0.16 seconds |
| Successful prediction status | HTTP 200 |
| Example prediction confidence | 99.99% |

Additional production metrics could include:

- Average API response time
- Request throughput
- Error rate
- Model classification accuracy
- Memory and CPU usage

These additional metrics were not measured in the current experiment.

## 12. Limitations

- The model is designed primarily for English sentiment analysis.
- It supports binary sentiment classification.
- Sarcasm and ambiguous sentences may be classified incorrectly.
- The first prediction may take longer because the model must be loaded.
- Automated API tests use mocked predictions.
- The application has not been evaluated under high production traffic.

## 13. Repository

GitHub repository:

https://github.com/selemispir/SWE_prime_413a

Project location:

`Task_3/Part_2_FastAPI/`

## 14. Conclusion

In this assignment, I developed a REST API for the sentiment analysis model implemented in Task 1.

I successfully tested real model inference through Swagger UI and created eight automated API tests using PyTest.

All eight local tests passed.

GitHub Actions was configured to support automatic testing.

This project demonstrates machine learning model integration, REST API development, input validation, automated testing, and continuous integration.