
import pandas as pd


def validate_students(data):
    """Validate student records before processing."""

    if data is None or data.empty:
        raise ValueError("Student dataset cannot be empty.")

    required_columns = ["Student_ID", "Name", "Marks"]

    if not all(column in data.columns for column in required_columns):
        raise ValueError("Required columns are missing.")

    data = data.copy()
    data["Marks"] = pd.to_numeric(data["Marks"], errors="raise")

    if data["Marks"].isnull().any():
        raise ValueError("Student marks cannot be missing.")

    if not data["Marks"].between(0, 100).all():
        raise ValueError("Marks must be between 0 and 100.")

    return data


def load_students(filename="students.csv"):
    """Load and validate student records."""

    try:
        data = pd.read_csv(filename)
        return validate_students(data)

    except FileNotFoundError:
        print("Error: Dataset file not found.")
        return None

    except pd.errors.EmptyDataError:
        print("Error: Dataset file is empty.")
        return None

    except (ValueError, TypeError) as error:
        print("Error: Invalid student data:", error)
        return None


def display_students(data):
    """Display student information."""

    if data is not None:
        print("\nStudent Information:")
        print(data)


def calculate_average(data):
    """Calculate average student marks."""

    if data is None or data.empty:
        return 0

    data = validate_students(data)
    return data["Marks"].mean()


def check_results(data):
    """Identify students who passed or failed."""

    if data is None:
        return None

    data = validate_students(data)
    results = data.copy()

    results["Result"] = results["Marks"].apply(
        lambda mark: "Pass" if mark >= 50 else "Fail"
    )

    return results


def display_summary(data):
    """Display a summary of student performance."""

    if data is None or data.empty:
        print("No student records available.")
        return

    results = check_results(data)

    print("\nStudent Summary")
    print("Total Students:", len(data))
    print("Average Marks:", calculate_average(data))
    print("Passed Students:", (results["Result"] == "Pass").sum())
    print("Failed Students:", (results["Result"] == "Fail").sum())


def main():
    """Run the Student Management Application."""

    data = load_students()

    if data is not None:
        display_students(data)
        display_summary(data)


if __name__ == "__main__":
    main()
