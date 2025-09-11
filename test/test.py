#Working code from hugging face. 
'''from transformers import pipeline

classifier = pipeline(
    task="text-classification", 
    model="SamLowe/roberta-base-go_emotions", 
    top_k=None
)

sentences = ["I am not having a great day"]
model_outputs = classifier(sentences)

print(model_outputs[0])
'''

# Downloading locally 

from transformers import AutoModelForSequenceClassification, AutoTokenizer

model = AutoModelForSequenceClassification.from_pretrained("SamLowe/roberta-base-go_emotions")
tokenizer = AutoTokenizer.from_pretrained("SamLowe/roberta-base-go_emotions")

model.save_pretrained("models/roberta-go-emotions")
tokenizer.save_pretrained("modelsroberta-go-emotions")
