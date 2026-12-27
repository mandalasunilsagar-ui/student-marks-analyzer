# Student Marks Analyzer

**Version:** 1.0.0  
**Language:** Python  
**Project Type:** Console-Based Application

## 1. Project Overview

Student Marks Analyzer is a Python-based application designed to manage student academic records and calculate academic performance.

The application allows users to add student information, enter subject-wise marks, calculate percentages and grades, search records, and generate academic reports.

## 2. Features

- Add new student records.
- Store student names and roll numbers.
- Enter marks for multiple subjects.
- Validate user input.
- Calculate total marks and average.
- Calculate percentage and grades.
- Determine PASS or FAIL.
- View all student records.
- Search students using roll numbers.
- Generate individual academic reports.
- Store records permanently using JSON.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| JSON | Data storage |
| Google Colab | Browser-based development |
| Google Drive | Persistent notebook data storage |
| GitHub | Source code management |

## 4. Project Structure

```text
student-marks-analyzer/
│
├── main.py
├── Student_Marks_Analyzer.ipynb
├── README.md
├── .gitignore
│
└── screenshots/
    ├── main-menu.png
    ├── Student-report.png
    └── json-storage.png
```

## 5. How to Run

### Standalone Python Application

1. Download or clone this repository.
2. Open the project folder.
3. Run the following command:

```bash
python main.py
```

4. Follow the menu instructions.

The standalone application stores its JSON data in `students.json` beside `main.py`.

### Google Colab Notebook

1. Open `Student_Marks_Analyzer.ipynb`.
2. Run the notebook cells.
3. Connect Google Drive when requested.
4. Use the application menu.

The Colab version stores records in the Google Drive project folder.

## 6. Sample Academic Calculation

| Subject | Marks |
|---|---:|
| Python | 80 |
| Mathematics | 90 |
| Total | 170/200 |

- Average: 85
- Percentage: 85%
- Grade: A
- Result: PASS

## 7. Grade Calculation

| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

A student passes when every subject has at least 35 marks.

## 8. Data Privacy

Student records are stored in JSON files.

The `.gitignore` file excludes `students.json` to help prevent accidental uploading of student records to the public repository.

Do not upload real or sensitive student information to a public repository.

## 9. Concepts Practiced

- Python variables and data types
- Conditional statements
- Loops
- Lists and dictionaries
- Functions
- Input validation
- File handling
- JSON serialization
- Exception handling
- Git and GitHub

## 10. Future Improvements

- Graphical user interface
- Export reports to PDF
- Student performance charts
- Database integration
- User authentication
- Admin dashboard

## 11. Project Status

**Version 1.0.0 – Initial console application**

Core student record management, academic calculations, JSON storage and GitHub organization have been developed.

## 12. Author

**MANDALA SUNILSAGAR**  
B.Tech – Computer Science and Engineering

---

*Developed as a practical Python learning project.*
