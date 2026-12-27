
import json
from pathlib import Path

# Student data is stored beside this Python file.
DATA_FILE = Path(__file__).resolve().with_name("students.json")


def load_students():
    """Load saved student records from JSON."""
    if not DATA_FILE.exists():
        print("No previous records found. Starting fresh.")
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            raise ValueError("Invalid database format.")

        print("Previous student records loaded successfully!")
        return records

    except (json.JSONDecodeError, ValueError) as error:
        print("Database error:", error)
        print("Existing file will not be overwritten.")
        return None

    except OSError as error:
        print("Could not read student records:", error)
        return None


def save_students():
    """Save student records to JSON."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        print("Student records saved successfully!")

    except OSError as error:
        print("Error saving records:", error)


def get_student_details():
    while True:
        name = input("Enter Student Name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    while True:
        roll_number = input("Enter Roll Number: ").strip()
        if roll_number:
            break
        print("Roll number cannot be empty.")

    return name, roll_number


def get_subject_count():
    while True:
        try:
            count = int(input("Enter Number of Subjects (1-20): "))
            if 1 <= count <= 20:
                return count
            print("Enter a number between 1 and 20.")
        except ValueError:
            print("Please enter a valid whole number.")


def get_valid_marks(subject_name):
    while True:
        try:
            marks = float(
                input(f"Enter marks for {subject_name} (0-100): ")
            )
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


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

        marks = get_valid_marks(subject_name)

        subjects.append({
            "name": subject_name,
            "marks": marks
        })

    return subjects


def calculate_result(subjects):
    marks = [subject["marks"] for subject in subjects]

    total = sum(marks)
    maximum = len(subjects) * 100
    average = total / len(subjects)
    percentage = (total / maximum) * 100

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

    result = "PASS" if all(mark >= 35 for mark in marks) else "FAIL"

    return {
        "total": total,
        "maximum": maximum,
        "average": average,
        "percentage": percentage,
        "grade": grade,
        "result": result
    }


def display_report(student):
    print("\n" + "=" * 45)
    print("         STUDENT ACADEMIC REPORT")
    print("=" * 45)

    print("Student Name:", student["name"])
    print("Roll Number:", student["roll_number"])

    print("\nSUBJECT-WISE MARKS")
    for subject in student["subjects"]:
        print(f'{subject["name"]}: {subject["marks"]}')

    performance = calculate_result(student["subjects"])

    print("\nACADEMIC PERFORMANCE")
    print("Total Marks:", performance["total"])
    print("Maximum Marks:", performance["maximum"])
    print("Average:", round(performance["average"], 2))
    print("Percentage:", round(performance["percentage"], 2), "%")
    print("Grade:", performance["grade"])
    print("Final Result:", performance["result"])
    print("=" * 45)


def add_student():
    print("\n========== ADD NEW STUDENT ==========")

    name, roll_number = get_student_details()

    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            print("A student with this roll number already exists.")
            return

    subjects = collect_subject_marks()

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
    print("\n========== ALL STUDENTS ==========")

    if not students:
        print("No student records available.")
        return

    print("Total Students:", len(students))

    for index, student in enumerate(students, start=1):
        performance = calculate_result(student["subjects"])

        print(f"\nStudent {index}")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Percentage:", round(performance["percentage"], 2), "%")
        print("Grade:", performance["grade"])
        print("Result:", performance["result"])


def search_student():
    roll_number = input("Enter Roll Number to Search: ").strip()

    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            print("\nStudent Found!")
            display_report(student)
            return

    print("Student not found.")


def view_student_report():
    roll_number = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            display_report(student)
            return

    print("No student record found.")


def main():
    while True:
        print("\n" + "=" * 45)
        print("          STUDENT MARKS ANALYZER")
        print("=" * 45)
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. View Student Report")
        print("5. Exit Application")
        print("=" * 45)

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
            print("\nThank you for using Student Marks Analyzer!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")

    save_students()


if __name__ == "__main__":
    loaded_students = load_students()

    if loaded_students is not None:
        students = loaded_students
        main()
    else:
        print("Application stopped to protect existing records.")
