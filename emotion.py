from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
m_name="j-hartmann/emotion-english-distilroberta-base"

emotions=["anger","disgust","fear","joy","neutral","sadness","surprise"]

token=AutoTokenizer.from_pretrained(m_name)
model = AutoModelForSequenceClassification.from_pretrained(m_name)


i=input("Enter text: ")
inputs=token(i,return_tensors="pt")

output=model(**inputs)
logits = output.logits


probability = torch.softmax(logits, dim=1)

print(logits)
print(probability)