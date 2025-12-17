import numpy as np

# ---------- Helper Functions ----------

def get_valid_name(prompt):
    while True:
        name = input(prompt).strip()
        if name.replace(" ", "").isalpha():
            return name
        else:
            print("❌ Invalid name! Use letters only (no numbers or symbols).")

def get_valid_mark(prompt):
    while True:
        try:
            mark = int(input(prompt))
            if 0 <= mark <= 100:
                return mark
            else:
                print("❌ Marks must be between 0 and 100.")
        except ValueError:
            print("❌ Please enter a valid integer.")

# ---------- Main Program ----------

# 1️⃣ Input number of students & subjects
while True:
    try:
        num_students = int(input("Enter number of students: "))
        num_subjects = int(input("Enter number of subjects: "))
        if num_students > 0 and num_subjects > 0:
            break
        else:
            print("❌ Numbers must be greater than 0.")
    except ValueError:
        print("❌ Please enter valid integers.")

# 2️⃣ Input student names
students = np.empty(num_students, dtype=object)
for i in range(num_students):
    students[i] = get_valid_name(f"Enter name of student {i+1}: ")

# 3️⃣ Input marks
marks = np.zeros((num_students, num_subjects), dtype=int)

for i in range(num_students):
    print(f"\nEnter marks for {students[i]}:")
    for j in range(num_subjects):
        marks[i][j] = get_valid_mark(f"  Subject {j+1}: ")

# 4️⃣ Display marks
print("\n📌 Marks Matrix:")
print(marks)

# 5️⃣ Calculations
total_marks = np.sum(marks, axis=1)
average_marks = np.mean(marks, axis=1)

print("\n📊 Student Performance:")
for i in range(num_students):
    print(f"{students[i]} -> Total: {total_marks[i]}, Average: {average_marks[i]:.2f}")

# 6️⃣ Top & Lowest scorer
top_index = np.argmax(total_marks)
low_index = np.argmin(total_marks)

print("\n🏆 Top Scorer:", students[top_index], "with", total_marks[top_index])
print("❌ Lowest Scorer:", students[low_index], "with", total_marks[low_index])

# 7️⃣ Subject-wise average
subject_avg = np.mean(marks, axis=0)
print("\n📚 Subject-wise Average Marks:")
for i in range(num_subjects):
    print(f"Subject {i+1}: {subject_avg[i]:.2f}")
