
def analyze_sentiment(text):
    text = text.lower()

    positive_words = [
        "good", "great", "excellent", "happy",
        "love", "awesome", "wonderful", "super"
    ]

    negative_words = [
        "bad", "worst", "sad", "hate",
        "poor", "terrible", "angry", "disappointed"
    ]

    positive_count = sum(word in text.split() for word in positive_words)
    negative_count = sum(word in text.split() for word in negative_words)

    if positive_count > negative_count:
        return "Positive 😊"
    elif negative_count > positive_count:
        return "Negative 😞"
    else:
        return "Neutral 😐"


print("AI Sentiment Analysis")
print("Type 'exit' to stop.")

while True:
    sentence = input("Enter a sentence: ")

    if sentence.lower().strip() == "exit":
        print("Thank you!")
        break

    result = analyze_sentiment(sentence)
    print("Sentiment:", result)
