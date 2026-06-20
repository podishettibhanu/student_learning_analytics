import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
df = pd.read_csv("cleaned_ai_learning_lab.csv")
df["total_score"] = df["assignment_score"] + df["quiz_score"]
conditions = [
    df["total_score"] >= 160,
    (df["total_score"] >= 120) & (df["total_score"] < 160),
    (df["total_score"] >= 80) & (df["total_score"] < 120),
    df["total_score"] < 80
]
choices = ["Excellent", "Good", "Average", "Needs Support"]
df["performance_level"] = np.select(conditions, choices, default="Average")
topic_score = df.groupby("topic")["total_score"].mean()
plt.figure(figsize=(10, 5))
topic_score.plot(kind="bar")
plt.title("Average Total Score by Topic")
plt.xlabel("Topic")
plt.ylabel("Average Total Score")
plt.tight_layout()
plt.savefig("topic_score_chart.png")
plt.close()
performance_count = df["performance_level"].value_counts()

plt.figure(figsize=(6, 4))
performance_count.plot(kind="bar")
plt.title("Student Count by Performance Level")
plt.xlabel("Performance Level")
plt.ylabel("Student Count")
plt.tight_layout()
plt.savefig("performance_level_chart.png")
plt.close()
attendance_count = df["attendance"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(
    attendance_count,
    labels=attendance_count.index,
    autopct="%1.1f%%"
)
plt.title("Attendance Distribution")
plt.savefig("attendance_chart.png")
plt.close()
study_hours = df.groupby("topic")["study_hours"].mean()

plt.figure(figsize=(10, 5))
study_hours.plot(kind="line", marker="o")
plt.title("Average Study Hours by Topic")
plt.xlabel("Topic")
plt.ylabel("Average Study Hours")
plt.tight_layout()
plt.savefig("study_hours_chart.png")
plt.close()
summary = {
    "Total number of students": int(len(df)),
    "Average assignment score": float(df["assignment_score"].mean()),
    "Average quiz score": float(df["quiz_score"].mean()),
    "Average study hours": float(df["study_hours"].mean()),
    "Most common topic": df["topic"].mode()[0]
}
with open("learning_summary.json", "w") as file:
    json.dump(summary, file, indent=4)

print("All charts and JSON file created successfully!")