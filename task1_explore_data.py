import pandas as pd

df = pd.read_csv("ai_learning_lab.csv")

print("Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nTopic Value Counts:")
print(df["topic"].value_counts())

print("\nAttendance Value Counts:")
print(df["attendance"].value_counts())