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

model.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models/RobertaBase_Emotion_classifier")
tokenizer.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models/RobertaBase_Emotion_classifier")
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


## Working code of reddit_suicide_flagger

'''
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline

model_name = "vibhorag101/roberta-base-suicide-prediction-phr"

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Load model using safetensors
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    trust_remote_code=True,   # if the model uses custom code
    use_safetensors=True      # this forces safetensors loading
)

# Create pipeline
suicide_classifier = pipeline("text-classification", model=model, tokenizer=tokenizer)

# Test sentence
text = "i am very depressed but i dont want to end my life but i dont know what to do?"
prediction = suicide_classifier(text)

print(prediction)
'''

## Downloading reddit_suicide_flagger
'''
from transformers import AutoModelForSequenceClassification, AutoTokenizer

model = AutoModelForSequenceClassification.from_pretrained("vibhorag101/roberta-base-suicide-prediction-phr")
tokenizer = AutoTokenizer.from_pretrained("vibhorag101/roberta-base-suicide-prediction-phr")

model.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models/reddit_suicide_flagger")
tokenizer.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models/reddit_suicide_flagger")
'''

## Working code of BlenderBot - 90m
'''
from transformers import pipeline

chatbot = pipeline("text2text-generation", model="facebook/blenderbot-90M", device=-1)

reply = chatbot("Hello", max_length=50)
print(reply[0]['generated_text'])

'''

## downloading BlenderBot - 90m
'''
from transformers import pipeline

chatbot = pipeline("text2text-generation", model="facebook/blenderbot-90M")

chatbot.model.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models/BlenderBot_response")
chatbot.tokenizer.save_pretrained("/Users/amanthakur/Documents/WORK/Major_Project/models/BlenderBot_response")

'''
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Choose the BlenderBot model
model_name = "facebook/blenderbot-90M"

# Load model + tokenizer from Hugging Face
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

# Save both locally
local_path = "/Users/amanthakur/Documents/WORK/Major_Project/models/blenderbot_90M"
tokenizer.save_pretrained(local_path)
model.save_pretrained(local_path)

print("Model and tokenizer saved locally!")
