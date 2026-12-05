# Import Libraries
from transformers import pipeline


# Sentiment Analysis Function
def analyze_sentiment(text):
    # Load the sentiment analysis pipeline
    sentiment_pipeline = pipeline("sentiment-analysis")

    # Analyze the sentiment of the input text
    result = sentiment_pipeline(text)

    return result
