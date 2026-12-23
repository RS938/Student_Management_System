
# Student Management System

## 1. Project Description

The Student Management System is a Python application
that manages student records and calculates academic
performance.

The application can:
- Load student information from a CSV file.
- Display student records.
- Calculate average marks.
- Identify pass and fail results.
- Generate a student summary.
- Validate student marks and handle errors.

## 2. Technologies Used

- Python
- Pandas
- Google Colab
- unittest

## 3. Installation Requirements

Python 3.x is required.

Install Pandas using:

pip install pandas

## 4. Project Files

- student_app.py: Main application source code.
- students.csv: Student dataset.
- test_student_app.py: Automated unit tests.
- README.md: Project documentation.

## 5. How to Run the Application

1. Open the project folder.
2. Make sure students.csv is available.
3. Run student_app.py.
4. View student information and summary.

## 6. How to Run Automated Tests

Execute the following command:

python -m unittest test_student_app.py

## 7. Input Validation

The application checks that student marks
are numeric and between 0 and 100.

It also handles missing files and invalid data.

## 8. Conclusion

The Student Management System provides a simple
and reliable way to manage student records.
Automated testing, validation and documentation
help improve software quality and maintainability.
