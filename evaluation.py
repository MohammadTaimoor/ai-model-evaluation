import pandas as pd

# Sample AI response evaluation dataset
data = {
    "Question": [
        "What is Python?",
        "What is AI?",
        "What is Machine Learning?",
        "What is Data Science?"
    ],
    "AI_Response": [
        "Python is a programming language.",
        "AI means Artificial Intelligence.",
        "ML is a part of AI.",
        "Data Science analyzes data."
    ],
    "Accuracy": [5, 5, 4, 5],
    "Relevance": [5, 4, 5, 5]
}

df = pd.DataFrame(data)

# Calculate evaluation score
df["Total_Score"] = (
    df["Accuracy"] + df["Relevance"]
) / 2

print("AI RESPONSE EVALUATION")
print(df)

print("\nAverage Score:")
print(df["Total_Score"].mean())

# Save results
df.to_csv("evaluation_results.csv", index=False)
print("\nEvaluation completed successfully!")

print("\nEvaluation completed successfully!")
