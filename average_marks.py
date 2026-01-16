marks = [80, 75, 90, 85, 70]
avg = sum(marks) / len(marks)
if avg >= 90:
    grade = "A"
elif avg >= 75:
    grade = "B"
elif avg >= 60:
    grade = "C"
else:
    grade = "D"
print(avg, grade)