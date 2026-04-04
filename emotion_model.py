from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np

class SentimentAnalyzer:
    def __init__(self):
        self.model_name = "j-hartmann/emotion-english-distilroberta-base"
        self.emotions = ["anger", "disgust", "fear", "joy", "neutral", "sadness", "surprise"]
        
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)

    def predict(self, text):
        if not text.strip():
            return None
        
        inputs = self.tokenizer(text, return_tensors="pt")
        outputs = self.model(**inputs)
        logits = outputs.logits
        
        probabilities = torch.softmax(logits, dim=1).detach().numpy()[0]
        
        result = {}
        for i, emotion in enumerate(self.emotions):
            result[emotion] = round(float(probabilities[i]) * 100, 2)
        
        top_emotion = self.emotions[np.argmax(probabilities)]
        
        return {
            "emotions": result,
            "label": top_emotion,
            "score": result[top_emotion]
        }

if __name__ == "__main__":
    analyzer = SentimentAnalyzer()
    print(analyzer.predict("I am happy today!"))
    print(analyzer.predict("I am very sad."))
    print(analyzer.predict("I'm so angry right now!"))
