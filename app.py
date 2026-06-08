# Step 4: Flask API to serve sentiment predictions
from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Load model once when server starts
print("Loading model...")
classifier = pipeline("sentiment-analysis")
print("Model ready!")

@app.route('/')
def home():
    return "Sentiment Analysis API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    review = data.get('review', '')

    if not review:
        return jsonify({'error': 'No review text provided'}), 400

    result = classifier(review)[0]

    return jsonify({
        'review': review,
        'sentiment': result['label'],
        'confidence': round(result['score'], 2)
    })

if __name__ == '__main__':
    app.run(debug=True)