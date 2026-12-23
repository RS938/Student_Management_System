
import unittest
import pandas as pd

from student_app import (
    validate_students,
    calculate_average,
    check_results
)


class TestStudentApplication(unittest.TestCase):

    def setUp(self):
        self.students = pd.DataFrame({
            "Student_ID": [101, 102],
            "Name": ["Ali", "Sara"],
            "Marks": [80, 60]
        })

    # Test 1: Normal case
    def test_calculate_average(self):
        result = calculate_average(self.students)
        self.assertEqual(result, 70)

    # Test 2: Boundary case
    def test_boundary_marks(self):
        data = pd.DataFrame({
            "Student_ID": [103],
            "Name": ["Ahmed"],
            "Marks": [50]
        })

        result = check_results(data)

        self.assertEqual(result.iloc[0]["Result"], "Pass")

    # Test 3: Invalid-input case
    def test_invalid_marks(self):
        data = pd.DataFrame({
            "Student_ID": [104],
            "Name": ["Omar"],
            "Marks": [120]
        })

        with self.assertRaises(ValueError):
            validate_students(data)


if __name__ == "__main__":
    unittest.main()
