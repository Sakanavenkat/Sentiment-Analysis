# Step 2: Rule-based Sentiment Analysis using TextBlob
from textblob import TextBlob

# Sample reviews to test
reviews = [
    "This movie was absolutely amazing! I loved every moment.",
    "Terrible film. Complete waste of time and money.",
    "It was okay, nothing special but not bad either.",
    "Outstanding performance by the cast. Highly recommend!",
    "Boring and predictable. I almost fell asleep."
]

print("=" * 50)
print("SENTIMENT ANALYSIS - TextBlob Baseline")
print("=" * 50)

for review in reviews:
    blob = TextBlob(review)
    score = blob.sentiment.polarity  # -1 to +1

    if score > 0.1:
        sentiment = "POSITIVE 😊"
    elif score < -0.1:
        sentiment = "NEGATIVE 😞"
    else:
        sentiment = "NEUTRAL 😐"

    print(f"\nReview : {review}")
    print(f"Score  : {score:.2f}")
    print(f"Result : {sentiment}")

print("\n" + "=" * 50)
print("Baseline complete!")