# Sentiment Analysis

An NLP project that analyzes sentiment of text
using TextBlob and DistilBERT transformer model.

## Tech Stack
- Python
- TextBlob (Rule-based baseline)
- DistilBERT (HuggingFace Transformers)
- Flask (REST API)
- PyTorch

## Project Structure
- baseline.py — TextBlob rule-based sentiment
- train.py — DistilBERT model predictions
- app.py — Flask REST API
- requirements.txt — All dependencies

## How to Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Run baseline
python baseline.py

### 3. Run DistilBERT model
python train.py

### 4. Run Flask API
python app.py

### 5. Test API
curl -X POST http://127.0.0.1:5000/predict
-H "Content-Type: application/json"
-d "{\"review\": \"This movie was fantastic!\"}"

## Results
| Model | Result |
|---|---|
| TextBlob | Rule-based polarity score |
| DistilBERT | 99-100% confidence |