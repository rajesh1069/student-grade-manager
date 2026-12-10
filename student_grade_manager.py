# ==========================================
# Project: Student Grade Manager
# Author: Rajagopal
# Course: Generative AI
# Assignment: Day 2
# ==========================================

# List to store student records
students = []


# 1. Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# 2. Function to add a student
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    try:
        marks = float(input("Enter marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Invalid marks. Enter marks between 0 and 100.")
            return

        grade = calculate_grade(marks)

        if marks >= 50:
            result = "Pass"
        else:
            result = "Fail"

        student = {
            "name": name,
            "marks": marks,
            "grade": grade,
            "result": result
        }

        students.append(student)

        print("\nStudent added successfully!")
        print(f"Name   : {name}")
        print(f"Marks  : {marks}")
        print(f"Grade  : {grade}")
        print(f"Result : {result}")

    except ValueError:
        print("Invalid input. Please enter numeric marks.")


# 3. Function to display all students
def display_students():
    if not students:
        print("\nNo student records available.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print(f"Name   : {student['name']}")
        print(f"Marks  : {student['marks']}")
        print(f"Grade  : {student['grade']}")
        print(f"Result : {student['result']}")
        print("-" * 30)

    print(f"Total students: {len(students)}")


# 4. Function to search for a student
def search_student():
    name = input("Enter student name to search: ").strip()

    found = False

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent found!")
            print(f"Name   : {student['name']}")
            print(f"Marks  : {student['marks']}")
            print(f"Grade  : {student['grade']}")
            print(f"Result : {student['result']}")
            found = True

    if not found:
        print("Student not found.")


# 5. Function to calculate class average
def class_average():
    if not students:
        print("\nNo student records available.")
        return

    total = sum(student["marks"] for student in students)
    average = total / len(students)

    print("\n===== CLASS AVERAGE =====")
    print(f"Total students : {len(students)}")
    print(f"Total marks    : {total}")
    print(f"Class average  : {average:.2f}%")


# 6. Function to display top scorer
def top_student():
    if not students:
        print("\nNo student records available.")
        return

    highest = max(student["marks"] for student in students)

    print("\n===== TOP SCORER =====")

    for student in students:
        if student["marks"] == highest:
            print(f"Name  : {student['name']}")
            print(f"Marks : {student['marks']}")
            print(f"Grade : {student['grade']}")


# 7. Function to display pass/fail summary
def class_summary():
    if not students:
        print("\nNo student records available.")
        return

    passed = 0
    failed = 0

    for student in students:
        if student["result"] == "Pass":
            passed += 1
        else:
            failed += 1

    pass_percentage = (passed / len(students)) * 100

    print("\n===== CLASS SUMMARY =====")
    print(f"Total students  : {len(students)}")
    print(f"Passed          : {passed}")
    print(f"Failed          : {failed}")
    print(f"Pass percentage : {pass_percentage:.2f}%")


# ==========================================
# Main application menu
# ==========================================

while True:

    print("\n================================")
    print("     STUDENT GRADE MANAGER")
    print("================================")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Calculate Class Average")
    print("5. Display Top Scorer")
    print("6. Display Class Summary")
    print("7. Exit")
    print("================================")

    choice = input("Enter your choice (1-7): ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        class_average()

    elif choice == "5":
        top_student()

    elif choice == "6":
        class_summary()

    elif choice == "7":
        print("\nThank you for using Student Grade Manager!")
        break

    else:
        print("Invalid choice. Please try again.")