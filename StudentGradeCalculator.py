num_subjects = int(input("Enter the number of subjects: "))
total_marks = 0

for i in range(1, num_subjects + 1):
    mark = float(input(f"Enter marks for subject {i} (out of 100): "))
    total_marks += mark

average = total_marks / num_subjects

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print(f"\nAverage Marks: {average:.2f}%")
print(f"Grade: {grade}")
