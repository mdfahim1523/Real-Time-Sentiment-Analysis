import torch
from transformers import pipeline

print("Torch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())

# quick pipeline test
sentiment = pipeline("sentiment-analysis")
print(sentiment("I am happy today!"))
