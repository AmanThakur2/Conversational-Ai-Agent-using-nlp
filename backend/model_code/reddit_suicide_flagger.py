#Loading Emotional_classification Model from models folders
# ------------------------------------------------------------------------------------ # 
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification

def Load_reddit_suicide_flagger(model_path="/Users/amanthakur/Documents/WORK/Major_Project/models/reddit_suicide_flagger"):
    try:
        tokenizer = AutoTokenizer.from_pretrained(model_path)
        model = AutoModelForSequenceClassification.from_pretrained(model_path)
        print("\n-----Model Successfully Loaded-----\n")
    except Exception as e:
        print("\n!!!!!Model Loading Failed!!!!!\n")
        print("\nError details:\n", e)
        return None   # ⬅️ don’t continue if failed

    return pipeline(
        task="text-classification",
        model=model,
        tokenizer=tokenizer,
    )

#                     This is fixed code for loading the model. 
# ------------------------------------------------------------------------------------ # 

#Single sentence - Testing
# ------------------------------------------------------------------------------------ # 
'''
if __name__ == "__main__":
    suicide_flagger =     suicide_flagger = Load_reddit_suicide_flagger()
    text = "i want to die"
    result = suicide_flagger([text])
    print(result[0])
'''
# ------------------------------------------------------------------------------------ # 


# Fucntion for seperate Inputs 
# ------------------------------------------------------------------------------------ # 

def suicide_classification(classifier, texts):
    if isinstance(texts, str):
        if not texts:
            return "\nNo text for classification\n"
        texts = [texts]
    
    if isinstance(texts, list) and not texts:
        return "\nNo text for classification\n"
    
    input_result = classifier(texts)
    return input_result

# Universal input fucntion above

# Cases of input below 

if __name__ == "__main__":
    suicide_flagger = Load_reddit_suicide_flagger()

    texts = ["i want to die"]
    ## ---- Enter multiple text here above --- ## 


#Case 1 - Multiple Sentences

    batch_result = suicide_classification(suicide_flagger,texts)
    if isinstance(batch_result,str):
        print ("\nNo text for classification\n")
    else:
        for t,r in zip(texts,batch_result):
            print(f"\n Input : {t}\n Prediction : {r}\n")

#Case 2 - User Input 

while True:
    user_input = input("\n-- Enter what you feel and if you want to end the conversation, type 'end' :- \n\n")
    if user_input.lower() == "end" :
        break
    if not user_input :
        print ("\nNo text for classification\n")
    
    user_input_result = suicide_classification(suicide_flagger,user_input)
    print(f"\nPrediction : {user_input_result[0]}\n")
