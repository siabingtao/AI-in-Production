from transformers import pipeline
import torch

# run the sentiment pipeline and summarisation pipeline once to download the models
print("Downloading sentiment analysis model...")
sentiment_pipeline = pipeline('sentiment-analysis', 
                              model='cardiffnlp/twitter-roberta-base-sentiment')
print("Downloading text summarisation model...")
summariser_pipeline = pipeline('summarization',
                               model = 'sshleifer/distilbart-cnn-6-6')
print("Models downloaded successfully!")
