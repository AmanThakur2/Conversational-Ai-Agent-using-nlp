#Working code from hugging face - RobertaBase_Emotion_classifier.
''' 
from transformers import pipeline

classifier = pipeline(
    task="text-classification", 
    model="SamLowe/roberta-base-go_emotions", 
    top_k=None
)

sentences = ["I am not having a great day"]
model_outputs = classifier(sentences)

print(model_outputs[0])
'''

# Downloading RobertaBase_Emotion_classifier
'''
from transformers import AutoModelForSequenceClassification, AutoTokenizer

model = AutoModelForSequenceClassification.from_pretrained("SamLowe/roberta-base-go_emotions")
tokenizer = AutoTokenizer.from_pretrained("SamLowe/roberta-base-go_emotions")

model.save_pretrained("models/roberta-go-emotions")
tokenizer.save_pretrained("modelsroberta-go-emotions")

'''

## Working code of Bert_Intent_classofier
'''
from transformers import AutoModelForSequenceClassification, AutoTokenizer, pipeline

model = AutoModelForSequenceClassification.from_pretrained("yeniguno/bert-uncased-intent-classification")
tokenizer = AutoTokenizer.from_pretrained("yeniguno/bert-uncased-intent-classification")

pipe = pipeline("text-classification", model=model, tokenizer=tokenizer)

text = "Play the song, Sam."
prediction = pipe(text)

print(prediction)
'''

## Downloading Bert_Intent_classofier
'''
from transformers import AutoModelForSequenceClassification, AutoTokenizer

model = AutoModelForSequenceClassification.from_pretrained("yeniguno/bert-uncased-intent-classification")
tokenizer = AutoTokenizer.from_pretrained("yeniguno/bert-uncased-intent-classification")

model.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models")
tokenizer.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models")
'''