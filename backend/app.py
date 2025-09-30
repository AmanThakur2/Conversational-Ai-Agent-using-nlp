from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# -----------------------------
# Add project root so we can import master_chat_simple
# -----------------------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from Master_code import (
    default_response,
    Load_bert_intent_classifier,
    Load_Roberta_Base_Emotion_classification_model,
    Load_reddit_suicide_flagger,
    input_classification,
    coping_strategy,
    chatbot
)

# -----------------------------
# Load all models once at API startup
# -----------------------------
intent_model = Load_bert_intent_classifier()
emotion_model = Load_Roberta_Base_Emotion_classification_model()
suicide_model = Load_reddit_suicide_flagger()

# -----------------------------
# Initialize Flask
# -----------------------------
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})  # Allow all origins

# -----------------------------
# Chat endpoint
# -----------------------------
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_input = data.get("user_input")

    if not user_input or not user_input.strip():
        return jsonify({"bot_response": "Please say something so I can respond."})

    try:
        # Run models
        intent_result = input_classification(intent_model, user_input)
        emotion_result = input_classification(emotion_model, user_input)
        suicide_result = input_classification(suicide_model, user_input)

        # Extract labels
        intent_label = intent_result[0]['label']
        emotion_label = emotion_result[0]['label']
        suicide_flag = suicide_result[0]['label']

        # Compose bot reply
        if suicide_flag.lower() == "suicide":
            bot_reply = (
                "I hear how much pain you’re in right now. "
                "You're not alone — if you're in danger, please reach out to a trusted person or call a crisis hotline immediately."
            )
        elif emotion_label.lower() == "sadness":
            bot_reply = default_response(user_input)
            bot_reply += f"\nSuggestion: {coping_strategy(emotion_label)}"
        else:
            bot_reply = default_response(user_input)

        return jsonify({"bot_response": bot_reply})

    except Exception as e:
        return jsonify({"bot_response": f"Error: {str(e)}"}), 500


# -----------------------------
# Run Flask server
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
