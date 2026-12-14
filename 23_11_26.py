# students = []
# n = int(input("Enter the number of students: "))

# for i in range(n):
#     class_number = int(input(f"Enter student #{i + 1}'s number in class: "))
#     name = input(f"Enter student #{i + 1}'s name: ")
#     surname = input(f"Enter student #{i + 1}'s surname: ")
#     grade = float(input(f"Enter student #{i + 1}'s grade: "))

#     while grade < 2 or grade > 6:
#         grade = float(input(f"Enter student #{i + 1}'s grade: "))

#     students.append([class_number, name, surname, grade])

# grades = [student[3] for student in students]
# biggest_grade = max(grades)

# print(f"Highest grade: {biggest_grade}")


class Student:
    def __init__(self, name, number, grade):
        self.name = name
        self.number = number
        self.grade = grade

    def print_student(self):
        print(f"{self.name} has grade {self.grade}")


students = [Student("Alex", 23, 2), Student("Kocak", 43, 5)]
for student in students:
    student.print_student()
