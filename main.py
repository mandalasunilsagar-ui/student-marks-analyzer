
# ============================================================
# STUDENT MARKS ANALYZER
# Complete Project - Version 1.0
# ============================================================

import os
import json
from pathlib import Path

# ------------------------------------------------------------
# 1. STORAGE CONFIGURATION
# ------------------------------------------------------------

try:
    from google.colab import drive

    drive.mount("/content/drive")

    DATA_FOLDER = Path(
        "/content/drive/MyDrive/Student-Marks-Analyzer"
    )

except ImportError:
    DATA_FOLDER = Path(__file__).resolve().parent

DATA_FOLDER.mkdir(parents=True, exist_ok=True)

DATA_FILE = DATA_FOLDER / "students.json"

DATA_LOAD_OK = True


# ------------------------------------------------------------
# 2. LOAD STUDENT RECORDS
# ------------------------------------------------------------

def load_students():
    global DATA_LOAD_OK

    if not DATA_FILE.exists():
        print("No previous records found. Starting fresh.")
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            raise ValueError("Invalid database format.")

        print("Previous student records loaded successfully!")
        return records

    except (json.JSONDecodeError, ValueError) as error:
        DATA_LOAD_OK = False
        print("Database error:", error)
        print("Saving disabled to protect existing records.")
        return []

    except OSError as error:
        DATA_LOAD_OK = False
        print("Storage error:", error)
        return []


# ------------------------------------------------------------
# 3. SAVE STUDENT RECORDS
# ------------------------------------------------------------

def save_students():
    if not DATA_LOAD_OK:
        print("Saving disabled to protect existing data.")
        return

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        print("Student records saved successfully!")

    except (OSError, TypeError) as error:
        print("Error saving records:", error)


# ------------------------------------------------------------
# 4. GET STUDENT DETAILS
# ------------------------------------------------------------

def get_student_details():

    while True:
        name = input("Enter Student Name: ").strip()

        if name:
            break

        print("Student name cannot be empty.")

    while True:
        roll_number = input("Enter Roll Number: ").strip()

        if roll_number:
            break

        print("Roll number cannot be empty.")

    return name, roll_number


# ------------------------------------------------------------
# 5. GET NUMBER OF SUBJECTS
# ------------------------------------------------------------

def get_subject_count():

    while True:
        try:
            count = int(input("Enter Number of Subjects: "))

            if 1 <= count <= 20:
                return count

            print("Enter a number between 1 and 20.")

        except ValueError:
            print("Enter a valid whole number.")


# ------------------------------------------------------------
# 6. GET VALID MARKS
# ------------------------------------------------------------

def get_valid_marks():

    while True:
        try:
            marks = float(input("Enter Marks (0-100): "))

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Enter valid numeric marks.")


# ------------------------------------------------------------
# 7. COLLECT SUBJECT MARKS
# ------------------------------------------------------------

def collect_subject_marks():

    subjects = []
    count = get_subject_count()

    for i in range(count):

        print(f"\nSubject {i + 1}")

        while True:
            subject_name = input("Enter Subject Name: ").strip()

            if subject_name:
                break

            print("Subject name cannot be empty.")

        marks = get_valid_marks()

        subjects.append({
            "name": subject_name,
            "marks": marks
        })

    return subjects


# ------------------------------------------------------------
# 8. CALCULATE RESULT
# ------------------------------------------------------------

def calculate_result(subjects):

    total = sum(subject["marks"] for subject in subjects)

    max_marks = len(subjects) * 100

    average = total / len(subjects)

    percentage = (total / max_marks) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    result = (
        "PASS"
        if all(subject["marks"] >= 35 for subject in subjects)
        else "FAIL"
    )

    return {
        "total": total,
        "max_marks": max_marks,
        "average": average,
        "percentage": percentage,
        "grade": grade,
        "result": result
    }


# ------------------------------------------------------------
# 9. ADD NEW STUDENT
# ------------------------------------------------------------

def add_student():

    print("\n===== ADD NEW STUDENT =====")

    name, roll_number = get_student_details()

    for student in students:

        if student["roll_number"].lower() == roll_number.lower():
            print("This roll number already exists!")
            return

    subjects = collect_subject_marks()

    performance = calculate_result(subjects)

    student = {
        "name": name,
        "roll_number": roll_number,
        "subjects": subjects,
        "performance": performance
    }

    students.append(student)

    save_students()

    print("Student added successfully!")


# ------------------------------------------------------------
# 10. DISPLAY STUDENT REPORT
# ------------------------------------------------------------

def display_report(student):

    performance = calculate_result(student["subjects"])

    print("\n===================================")
    print("        STUDENT MARKS REPORT")
    print("===================================")

    print("Student Name:", student["name"])
    print("Roll Number:", student["roll_number"])

    print("\nSubject Details:")

    for subject in student["subjects"]:
        print(subject["name"], ":", subject["marks"])

    print("\nTotal Marks:",
          performance["total"],
          "/",
          performance["max_marks"])

    print("Average:", round(performance["average"], 2))

    print("Percentage:",
          round(performance["percentage"], 2), "%")

    print("Grade:", performance["grade"])
    print("Result:", performance["result"])

    print("===================================")


# ------------------------------------------------------------
# 11. VIEW ALL STUDENTS
# ------------------------------------------------------------

def view_all_students():

    print("\n===== ALL STUDENTS =====")

    if not students:
        print("No student records available.")
        return

    for index, student in enumerate(students, start=1):

        performance = calculate_result(student["subjects"])

        print(f"\nStudent {index}")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])

        print("Percentage:",
              round(performance["percentage"], 2), "%")

        print("Grade:", performance["grade"])
        print("Result:", performance["result"])


# ------------------------------------------------------------
# 12. SEARCH STUDENT
# ------------------------------------------------------------

def search_student():

    print("\n===== SEARCH STUDENT =====")

    roll_number = input("Enter Roll Number: ").strip()

    for student in students:

        if student["roll_number"].lower() == roll_number.lower():
            print("\nStudent Found!")
            display_report(student)
            return

    print("Student not found.")


# ------------------------------------------------------------
# 13. VIEW INDIVIDUAL REPORT
# ------------------------------------------------------------

def view_student_report():

    print("\n===== STUDENT REPORT =====")

    roll_number = input("Enter Roll Number: ").strip()

    for student in students:

        if student["roll_number"].lower() == roll_number.lower():
            display_report(student)
            return

    print("Student not found.")


# ------------------------------------------------------------
# 14. MAIN MENU
# ------------------------------------------------------------

def main():

    while True:

        print("\n===================================")
        print("       STUDENT MARKS ANALYZER")
        print("===================================")

        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. View Student Report")
        print("5. Exit")

        print("===================================")

        choice = input("Enter Your Choice (1-5): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_all_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            view_student_report()

        elif choice == "5":
            save_students()
            print("\nThank you for using Student Marks Analyzer!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


# ------------------------------------------------------------
# 15. START APPLICATION
# ------------------------------------------------------------

students = load_students()

if __name__ == "__main__":
    main()
