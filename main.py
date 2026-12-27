
import json
import os
from pathlib import Path

# Student records are stored locally beside this Python file.
DATA_FILE = Path(__file__).resolve().parent / "students.json"


def load_students():
    """Load student records from the JSON file."""
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print("Warning: Invalid data format. Records were not loaded.")
            return None

        print("Previous student records loaded successfully!")
        return data

    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not load student records: {error}")
        return None


def save_students():
    """Save student records safely to the JSON file."""
    temporary_file = DATA_FILE.with_suffix(".tmp")

    try:
        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        os.replace(temporary_file, DATA_FILE)
        print("Student records saved successfully!")

    except (OSError, TypeError) as error:
        print(f"Could not save student records: {error}")

        if temporary_file.exists():
            temporary_file.unlink()


def get_non_empty_input(prompt):
    """Accept only non-empty input."""
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty. Please try again.")


def get_subject_count():
    """Accept a subject count between 1 and 20."""
    while True:
        try:
            count = int(input("Enter Number of Subjects: "))

            if 1 <= count <= 20:
                return count

            print("Please enter a number between 1 and 20.")

        except ValueError:
            print("Please enter a valid whole number.")


def get_valid_marks(subject_name):
    """Accept marks between 0 and 100."""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject_name}: "))

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def calculate_result(subjects):
    """Calculate total, average, percentage, grade and result."""
    total = sum(subject["marks"] for subject in subjects)
    maximum_marks = len(subjects) * 100
    average = total / len(subjects)
    percentage = (total / maximum_marks) * 100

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
        "maximum_marks": maximum_marks,
        "average": average,
        "percentage": percentage,
        "grade": grade,
        "result": result
    }


def display_report(student):
    """Display an individual student's marks report."""
    performance = calculate_result(student["subjects"])

    print("\n========== STUDENT REPORT ==========")
    print(f"Student Name : {student['name']}")
    print(f"Roll Number  : {student['roll_number']}")
    print("------------------------------------")

    for number, subject in enumerate(student["subjects"], start=1):
        print(f"{number}. {subject['name']}: {subject['marks']}")

    print("------------------------------------")
    print(
        f"Total       : {performance['total']}"
        f"/{performance['maximum_marks']}"
    )
    print(f"Average     : {performance['average']:.2f}")
    print(f"Percentage  : {performance['percentage']:.2f}%")
    print(f"Grade       : {performance['grade']}")
    print(f"Result      : {performance['result']}")
    print("====================================")


def add_student():
    """Collect and save a new student's details."""
    print("\n========== ADD NEW STUDENT ==========")

    name = get_non_empty_input("Enter Student Name: ")
    roll_number = get_non_empty_input("Enter Roll Number: ")

    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            print("This roll number already exists!")
            return

    count = get_subject_count()
    subjects = []

    for number in range(1, count + 1):
        print(f"\nSubject {number}")

        subject_name = get_non_empty_input("Enter Subject Name: ")
        marks = get_valid_marks(subject_name)

        subjects.append({
            "name": subject_name,
            "marks": marks
        })

    student = {
        "name": name,
        "roll_number": roll_number,
        "subjects": subjects
    }

    students.append(student)
    save_students()

    print("\nStudent added successfully!")
    display_report(student)


def view_all_students():
    """Display all student records."""
    print("\n========== ALL STUDENTS ==========")

    if not students:
        print("No student records found.")
        return

    for number, student in enumerate(students, start=1):
        performance = calculate_result(student["subjects"])

        print(f"\nStudent {number}")
        print(f"Name       : {student['name']}")
        print(f"Roll Number: {student['roll_number']}")
        print(f"Percentage : {performance['percentage']:.2f}%")
        print(f"Grade      : {performance['grade']}")
        print(f"Result     : {performance['result']}")

    print("\n==================================")


def search_student():
    """Search for a student using their roll number."""
    roll_number = get_non_empty_input("Enter Roll Number to Search: ")

    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            display_report(student)
            return

    print("Student not found!")


def view_student_report():
    """Display a report using the student's roll number."""
    roll_number = get_non_empty_input("Enter Roll Number: ")

    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            display_report(student)
            return

    print("Student not found!")


def main():
    """Display the application menu."""
    while True:
        print("\n===== STUDENT MARKS ANALYZER =====")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. View Student Report")
        print("5. Exit")

        choice = input("Enter Your Choice: ").strip()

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
            print("Thank you for using Student Marks Analyzer!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


# Load existing records before starting the application.
students = load_students()

if students is None:
    print("Application stopped to protect existing records.")
else:
    if __name__ == "__main__":
        main()
