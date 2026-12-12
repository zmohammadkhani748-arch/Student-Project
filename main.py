
from Student import Avg, max, min, check_status


student_name = input("Enter student name: ")

grades = [15, 18, 20, 17]


average = Avg(grades)
highest = max(grades)
lowest = min(grades)
status = check_status(average)


print("\nStudent:", student_name)
print("Avg =", average)
print("max =", highest)
print("min =", lowest)
print("status =", status)
