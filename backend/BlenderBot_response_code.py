
from transformers import pipeline

# Load BlenderBot model (CPU: device=-1, GPU: device=0+)
chatbot = pipeline("text2text-generation", model="facebook/blenderbot-90M", device=-1)

print("\n----- BlenderBot Chatbot Ready -----\nType 'end' to exit.\n")

# Interactive conversation loop
while True:
    user_input = input("You: ")
    if user_input.lower() == "end":
        print("Exiting chatbot. Goodbye!")
        break
    if not user_input.strip():
        print("Please enter some text.")
        continue

    # Generate response
    response = chatbot(user_input, max_length=50)
    print(f"Bot: {response[0]['generated_text']}\n")

