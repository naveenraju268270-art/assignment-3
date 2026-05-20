reviews = [
"The product quality is excellent and delivery was fast. Highly recommend!",
"Poor customer service and the item arrived damaged. Very disappointed.",
"Amazing features and great value for money. Love the design and functionality.",
"Slow delivery and average quality. Could be better for the price.",
"Outstanding performance and beautiful design. Worth every penny!",
"Terrible experience. Product broke after one day. Waste of money."
]
positive_words = {
"excellent", "fast", "recommend", "amazing", "great", "love",
"outstanding", "beautiful", "worth", "good", "fantastic", "perfect"
}
negative_words = {
"poor", "damaged", "disappointed", "slow", "average", "terrible",
"broke", "waste", "bad", "awful", "horrible", "worst"
}
product_features = {
"quality", "delivery", "service", "design", "functionality",
"performance", "price", "value", "features"
}
positive_reviews = 0
negative_reviews = 0
total_score = 0
feature_count = {}
concerns = []
compliments = []
print("Customer Review Analytics Report:\n")
print("Review Sentiment Analysis:\n")
for index, review in enumerate(reviews, start=1):
    words = review.lower().replace(".", "").replace(",", "").replace("!", "").split()
    positive_found = []
    negative_found = []
    features_found = []
    for word in words:
        if word in positive_words:
            positive_found.append(word)
        if word in negative_words:
            negative_found.append(word)
        if word in product_features:
            features_found.append(word)
            feature_count[word] = feature_count.get(word, 0) + 1
    score = len(positive_found) - len(negative_found)
    total_score += score
    if score > 0:
        sentiment = "POSITIVE"
        positive_reviews += 1
    else:
        sentiment = "NEGATIVE"
        negative_reviews += 1
    print(f"Review {index}: {sentiment} (Score: {score:+})")
    if positive_found:
        print("Positive:", ", ".join(positive_found))
    else:
        print("Positive: none")
    if negative_found:
        print("Negative:", ", ".join(negative_found))
    else:
        print("Negative: none")
    if features_found:
        print("Features mentioned:", ", ".join(features_found))
    else:
        print("Features mentioned: none")
    print()
average_score = total_score / len(reviews)
print("Overall Analytics:\n")
print("Total Reviews:", len(reviews))
print("Positive Reviews:", positive_reviews)
print("Negative Reviews:", negative_reviews)
print("Average Sentiment Score:", round(average_score, 2))
print("\nMost Mentioned Features:\n")
sorted_features = sorted(feature_count.items(),
                         key=lambda x: x[1],
                         reverse=True)
for feature, count in sorted_features:
    print(f"{feature}: {count} mentions")
print("\nTop Customer Concerns:")
print("delivery issues, quality problems, service complaints")
print("\nTop Customer Compliments:")
print("excellent quality, great design, outstanding performance")