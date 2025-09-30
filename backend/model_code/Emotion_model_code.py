#Loading Emotional_classification Model from models folders
# ------------------------------------------------------------------------------------ # 
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification

def Load_Roberta_Base_Emotion_classification_model(model_path="/Users/amanthakur/Documents/WORK/Major_Project/models/RobertaBase_Emotion_classifier"):
    try:
        tokenizer = AutoTokenizer.from_pretrained(model_path)
        model = AutoModelForSequenceClassification.from_pretrained(model_path)
        print("-----Model Successfully Loaded-----")
    except Exception as e:
        print("!!!!!Model Loading Failed!!!!!")
        print("Error details:", e)
        return None   # ⬅️ don’t continue if failed

    return pipeline(
        task="text-classification",
        model=model,
        tokenizer=tokenizer,
        top_k=5
    )

#                     This is fixed code for loading the model. 
# ------------------------------------------------------------------------------------ # 


#Single sentence - Testing
# ------------------------------------------------------------------------------------ # 
'''
if __name__ == "__main__":
    emotion_classifier = Load_Roberta_Base_Emotion_classification_model()
    text = "I am not having a great day"
    result = emotion_classifier([text])
    print(result[0])

# ------------------------------------------------------------------------------------ # 
'''

# Fucntion for seperate Inputs 
# ------------------------------------------------------------------------------------ # 

def input_classification(classifier, texts):
    if isinstance(texts, str):
        if not texts:
            return "No text for classification"
        texts = [texts]
    
    if isinstance(texts, list) and not texts:
        return "No text for classification"
    
    input_result = classifier(texts)
    return input_result

# Universal input fucntion above

# Cases of input below 

if __name__ == "__main__":
    emotion_classifier = Load_Roberta_Base_Emotion_classification_model()

    texts = ["i think i am in love"
    ]
    ## ---- Enter multiple text here above --- ## 


#Case 1 - Multiple Sentences

    batch_result = input_classification(emotion_classifier,texts)
    if isinstance(batch_result,str):
        print ("No text for classification")
    else:
        for t,r in zip(texts,batch_result):
            print(f"\n Input : {t}\n Prediction : {r}")

#Case 2 - User Input 

while True:
    user_input = input("-- Enter what you feel and if you want to end the conversation, type 'end' :- \n")
    if user_input.lower() == "end" :
        break
    if not user_input :
        print ("No text for classification")
    
    user_input_result = input_classification(emotion_classifier,user_input)
    print(f"\nPrediction : {user_input_result[0]}")
