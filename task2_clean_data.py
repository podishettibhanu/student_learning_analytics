import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("ai_learning_lab.csv")

# Remove duplicates
df = df.drop_duplicates()

# Remove extra spaces
df["student_name"] = df["student_name"].str.strip()
df["topic"] = df["topic"].str.strip()
df["tool_used"] = df["tool_used"].str.strip()

# Convert to title case
df["attendance"] = df["attendance"].str.strip().str.title()
df["lab_completed"] = df["lab_completed"].str.strip().str.title()
df["api_used"] = df["api_used"].str.strip().str.title()

# Invalid assignment_score
df.loc[(df["assignment_score"] < 0) | (df["assignment_score"] > 100), "assignment_score"] = np.nan

# Invalid quiz_score
df.loc[(df["quiz_score"] < 0) | (df["quiz_score"] > 100), "quiz_score"] = np.nan

# Invalid study_hours
df.loc[df["study_hours"] < 0, "study_hours"] = np.nan

# Invalid feedback_rating
df.loc[(df["feedback_rating"] < 1) | (df["feedback_rating"] > 5), "feedback_rating"] = np.nan

# Fill missing values
df["assignment_score"] = df["assignment_score"].fillna(df["assignment_score"].mean())
df["quiz_score"] = df["quiz_score"].fillna(df["quiz_score"].mean())
df["study_hours"] = df["study_hours"].fillna(df["study_hours"].median())
df["feedback_rating"] = df["feedback_rating"].fillna(df["feedback_rating"].median())

# Print results
print("Shape of cleaned DataFrame:")
print(df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Save cleaned file
df.to_csv("cleaned_ai_learning_lab.csv", index=False)

print("\ncleaned_ai_learning_lab.csv saved successfully!")