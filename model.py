from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

model_name = "roberta-base-openai-detector"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

def predict(text):

    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)

    outputs = model(**inputs)

    probs = torch.nn.functional.softmax(outputs.logits, dim=-1)

    fake_prob = probs[0][0].item()
    real_prob = probs[0][1].item()

    label = "Fake News" if fake_prob > real_prob else "Real News"

    return label, fake_prob, real_prob
