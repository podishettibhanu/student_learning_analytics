import pandas as pd
import numpy as np

# Load cleaned data
df = pd.read_csv("cleaned_ai_learning_lab.csv")

# Create total_score
df["total_score"] = df["assignment_score"] + df["quiz_score"]

# Create performance_level
conditions = [
    df["total_score"] >= 160,
    (df["total_score"] >= 120) & (df["total_score"] <= 159),
    (df["total_score"] >= 80) & (df["total_score"] <= 119),
    df["total_score"] < 80
]

choices = ["Excellent", "Good", "Average", "Needs Support"]

df["performance_level"] = np.select(
    conditions,
    choices,
    default="Average"
)

# Average scores
print("Average Assignment Score:")
print(df["assignment_score"].mean())

print("\nAverage Quiz Score:")
print(df["quiz_score"].mean())

print("\nAverage Study Hours:")
print(df["study_hours"].mean())

# Performance level count
print("\nPerformance Level Counts:")
print(df["performance_level"].value_counts())

# Topic-wise average score
print("\nTopic-wise Average Total Score:")
print(df.groupby("topic")["total_score"].mean())

# Batch-wise average score
print("\nBatch-wise Average Total Score:")
print(df.groupby("batch")["total_score"].mean())

# Needs Support students
print("\nStudents Needing Support:")
print(
    df[df["performance_level"] == "Needs Support"][
        ["student_id", "student_name", "total_score"]
    ]
)