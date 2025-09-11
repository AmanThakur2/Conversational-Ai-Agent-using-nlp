# Conversational Agent using NLP

## Project Overview
This project is a **Conversational Agent** with the following capabilities:  
- **Emotion Detection**  
- **Empathetic Response Generation**  
- **Coping Suggestions**  

It consists of:  
- **Backend** – Model inference & API  
- **Frontend** – User interface for interaction  
- **Emotion Classification Model** – Fine-tuned RoBERTa model  

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/conversational-agent.git
cd conversational-agent
```
### 2. Create and activate virtual environment
```
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
```
OR
```
venv\Scripts\activate      # Windows
```
### 3. Install dependencies
```
pip install -r requirements.txt
```
### 4. Download the Model
This project uses a fine-tuned RoBERTa Emotion Classifier.

Option 1: Using Hugging Face
```
from huggingface_hub import hf_hub_download

hf_hub_download(
    repo_id="your-username/conversational-agent-model",
    filename="model.safetensors",
    local_dir="models/RobertaBase_Emotion_classifier"
)
```
Option 2: Manual download
Download the model file and place it inside:
```
models/RobertaBase_Emotion_classifier/
```
### 5. Run Backend
Run the backend server or model inference script:
```
python backend/Emotion_model_code.py
```
### 6. Run Frontend
Run the frontend user interface:
```
cd frontend
npm install
npm start
The frontend will typically open at http://localhost:3000 in your browser.
```

📂 Project Structure
```
backend/     → Model inference & API code
frontend/    → User interface (React/JS)
dataset/     → Raw and processed datasets
models/      → Model weights/configs (ignored in Git)
notebooks/   → Jupyter notebooks for experimentation
docs/        → Documentation & reports
```