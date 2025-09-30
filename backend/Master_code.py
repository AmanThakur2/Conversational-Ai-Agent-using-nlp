# master_chat_simple.py
import os
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification

# ------------------------ Load Models ------------------------ #
def Load_bert_intent_classifier():

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    model_path = os.path.join(project_root, "models", "Bert_intent_classifier")

    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)

    print("\n-----Intent Model Loaded Successfully-----\n")
    return pipeline(task="text-classification", model=model, tokenizer=tokenizer)

def Load_Roberta_Base_Emotion_classification_model():

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    model_path = os.path.join(project_root, "models", "RobertaBase_Emotion_classifier")

    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)

    print("\n-----Emotion Model Loaded Successfully-----\n")
    return pipeline(task="text-classification", model=model, tokenizer=tokenizer)

def Load_reddit_suicide_flagger():
    
    
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    model_path = os.path.join(project_root, "models", "reddit_suicide_flagger")
    
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)

    print("\n-----Suicide Model Loaded Successfully-----\n")
    return pipeline(task="text-classification", model=model, tokenizer=tokenizer)

# ------------------------ Loading BlenderBot ------------------------ #

chatbot = pipeline("text2text-generation", model="facebook/blenderbot-90M", device=-1)


# ------------------------ Universal Input ------------------------ #
def input_classification(classifier, texts):
    if isinstance(texts, str):
        if not texts:
            return "\nNo text for classification\n"
        texts = [texts]
    if isinstance(texts, list) and not texts:
        return "\nNo text for classification\n"
    return classifier(texts)

# ------------------------ Coping Strategies ------------------------ #
def coping_strategy(emotion_label):
    strategies = {
        "sadness": "Writing down your feelings or talking with someone you trust may help.",
        #"anxiety": "Try breathing exercises or grounding techniques to calm your mind.",
        #"anger": "A short walk or listening to calming music might help.",
        #"loneliness": "Reaching out to a friend or loved one could help you feel connected.",
    }
    return strategies.get(emotion_label, "Taking a short break and doing something you enjoy can help.")


# ------------------------ Chatbot Response Placeholder ------------------------ #
# Default conversational response function
def default_response(user_input, max_length=50):
    if not user_input.strip():
        return "Please say something so I can respond."
    
    response = chatbot(user_input, max_length=max_length)
    return response[0]['generated_text']

# ------------------------ Main Chat Pipeline ------------------------ #
if __name__ == "__main__":
    # Load all models once
    intent_model = Load_bert_intent_classifier()
    emotion_model = Load_Roberta_Base_Emotion_classification_model()
    suicide_model = Load_reddit_suicide_flagger()

    print("\nChatbot ready. Type 'end' to exit.\n")
    print("-------------------------------------------")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == "end":
            print("")
            break
        if not user_input.strip():
            print("\nNo text entered\n")
            continue

        # Run models
        intent_result = input_classification(intent_model, user_input)
        emotion_result = input_classification(emotion_model, user_input)
        suicide_result = input_classification(suicide_model, user_input)

        # Extract labels
        intent_label = intent_result[0]['label']
        emotion_label = emotion_result[0]['label']
        suicide_flag = suicide_result[0]['label']  # convert to True/False if needed

        print(f"\nIntent: {intent_label}\nEmotion: {emotion_label}\nSuicide: {suicide_flag}\n")
        print("-------------------------------------------\n")

        if suicide_flag.lower() == "suicide":  # adjust based on your model labels
            bot_reply = ("I hear how much pain you’re in right now. "
                            "You're not alone — if you're in danger, please reach out to a trusted person or call a crisis hotline immediately.")
        elif emotion_label.lower() == "sadness":
            # Default reply + coping suggestion for sadness
            bot_reply = default_response(user_input)
            bot_reply += f"\nSuggestion: {coping_strategy(emotion_label)}"
        else:
            bot_reply = default_response(user_input)  # fallback for other emotions/intents
            
        print(f"Bot: {bot_reply}\n")

# ------ Testing Master Model Ready -------- #