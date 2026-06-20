import pandas as pd
import sqlite3
df = pd.read_csv("cleaned_ai_learning_lab.csv")
df["total_score"] = df["assignment_score"] + df["quiz_score"]
conn = sqlite3.connect("learning_lab.db")
df.to_sql("student_learning", conn, if_exists="replace", index=False)
print("Average Assignment Score by Topic:")
query1 = """
SELECT topic, AVG(assignment_score)
FROM student_learning
GROUP BY topic;
"""
print(pd.read_sql_query(query1, conn))
print("\nStudent Count by Batch:")
query2 = """
SELECT batch, COUNT(*)
FROM student_learning
GROUP BY batch;
"""
print(pd.read_sql_query(query2, conn))
print("\nStudents with Total Score Below 80:")
query3 = """
SELECT student_name, total_score
FROM student_learning
WHERE total_score < 80;
"""
print(pd.read_sql_query(query3, conn))
conn.close()