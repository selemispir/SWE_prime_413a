
from transformers import pipeline


classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
    device="cpu"
)


text = input("Enter an English sentence: ")


result = classifier(text)[0]


print("Sentiment:", result["label"])
print("Confidence:", round(result["score"] * 100, 2), "%")
