# Step 3: Sentiment Analysis using DistilBERT
from transformers import pipeline

# Load pre-trained DistilBERT sentiment model
print("Loading DistilBERT model... please wait")
classifier = pipeline("sentiment-analysis")

# Same reviews as baseline
reviews = [
    "This movie was absolutely amazing! I loved every moment.",
    "Terrible film. Complete waste of time and money.",
    "It was okay, nothing special but not bad either.",
    "Outstanding performance by the cast. Highly recommend!",
    "Boring and predictable. I almost fell asleep."
]

print("=" * 55)
print("SENTIMENT ANALYSIS - DistilBERT Model")
print("=" * 55)

for review in reviews:
    result = classifier(review)[0]
    label = result['label']
    score = result['score']

    print(f"\nReview : {review}")
    print(f"Result : {label} (confidence: {score:.2f})")

print("\n" + "=" * 55)
print("DistilBERT analysis complete!")