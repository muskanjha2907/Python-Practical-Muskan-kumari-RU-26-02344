# Name: MUSKAN KUMARI | Roll No: RU-26-02344 | Unit: 1 | Question: 1.3

n = int(input("Enter number of students: "))
students_list = []

for i in range(n):
    print(f"\nStudent {i+1}:")
    roll = input("Roll No: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Subject {j+1} marks: ")) for j in range(4))
    students_list.append((roll, name, marks))

gradebook = tuple(students_list)

def get_grade(pct):
    if pct >= 90: return 'A'
    elif pct >= 75: return 'B'
    elif pct >= 60: return 'C'
    elif pct >= 40: return 'D'
    return 'F'

results = []
subj_totals = [0, 0, 0, 0]
pass_all_count = 0

print("\n--- Student Gradebook ---")
print(f"{'Roll':<10}{'Name':<15}{'Total':<10}{'Percent':<10}{'Grade'}")
for roll, name, marks in gradebook:
    total = sum(marks)
    pct = total / 4
    grade = get_grade(pct)
    results.append((name, pct))
    print(f"{roll:<10}{name:<15}{total:<10.1f}{pct:<10.2f}{grade}")
    
    for idx in range(4):
        subj_totals[idx] += marks[idx]
    if all(m >= 40 for m in marks):
        pass_all_count += 1

ranked = tuple(name for name, _ in sorted(results, key=lambda x: x[1], reverse=True))
topper = max(results, key=lambda x: x[1])
lowest = min(results, key=lambda x: x[1])

print(f"\nClass Topper: {topper[0]} ({topper[1]:.2f}%)")
print(f"Lowest Scorer: {lowest[0]} ({lowest[1]:.2f}%)")
print("Subject-wise Averages:", [round(t / n, 2) for t in subj_totals])
print("Students Passing All Subjects:", pass_all_count)
print("Ranked Students Tuple:", ranked)