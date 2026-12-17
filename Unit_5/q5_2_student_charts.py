# Name: MUSKAN KUMARI | Roll No: RU-26-02344 | Unit: 5 | Question: 5.2
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
np.random.seed(10)

subjects = ["Math", "Physics", "Chemistry", "Python", "English"]
df = pd.DataFrame(np.random.randint(45, 99, size=(20, 5)), columns=subjects)
df["Total"] = df.sum(axis=1)
df["Percentage"] = df["Total"] / 5

def assign_grade(p):
    if p >= 85: return "A"
    elif p >= 75: return "B"
    elif p >= 65: return "C"
    elif p >= 50: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(assign_grade)

# (a) Bar Chart: Subject Averages
avg_marks = df[subjects].mean()
plt.figure(figsize=(7, 5))
bars = plt.bar(subjects, avg_marks, color=["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f"])
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f"{bar.get_height():.1f}", ha="center")
plt.title("Average Marks per Subject")
plt.ylabel("Marks")
plt.ylim(0, 105)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.savefig(os.path.join(base_dir, "bar_chart.png"), dpi=300, bbox_inches="tight")
plt.close()

# (b) Pie Chart: Grade Distribution
grade_counts = df["Grade"].value_counts()
explode = [0.1 if i == 0 else 0 for i in range(len(grade_counts))]
plt.figure(figsize=(6, 6))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=140)
plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.savefig(os.path.join(base_dir, "pie_chart.png"), dpi=300, bbox_inches="tight")
plt.close()

# (c) Histogram: Overall Percentages
plt.figure(figsize=(7, 5))
plt.hist(df["Percentage"], bins=6, color="#4e79a7", edgecolor="black", alpha=0.8)
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.savefig(os.path.join(base_dir, "histogram.png"), dpi=300, bbox_inches="tight")
plt.close()

print("All 3 charts saved successfully in Unit_5 folder!")