
from functools import lru_cache

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator


app = FastAPI(
    title="Sentiment Analysis API",
    description="Sentiment analysis using DistilBERT",
    version="1.0.0"
)

MODEL_NAME = (
    "distilbert/"
    "distilbert-base-uncased-finetuned-sst-2-english"
)


@lru_cache(maxsize=1)
def get_classifier():
    from transformers import pipeline

    return pipeline(
        "sentiment-analysis",
        model=MODEL_NAME,
        device="cpu"
    )


class SentimentRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Text cannot be empty")

        return value


class SentimentResponse(BaseModel):
    text: str
    sentiment: str
    confidence: float


@app.get("/")
def home():
    return {
        "message": "Welcome to Sentiment Analysis API",
        "model": MODEL_NAME
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=SentimentResponse)
def predict(request: SentimentRequest):
    classifier = get_classifier()

    result = classifier(
        request.text,
        truncation=True
    )[0]

    return SentimentResponse(
        text=request.text,
        sentiment=result["label"],
        confidence=round(result["score"] * 100, 2)
    )
