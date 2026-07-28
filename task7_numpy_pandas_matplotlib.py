""" Scientific Modules - NumPy, Pandas & Matplotlib """

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def numpy_examples():
    """b. & c. NumPy array creation, statistics, reshape, arithmetic."""
    # b. Create a 1D array of 10 numbers; compute mean and sum; reshape
    numbers = np.array([12, 45, 7, 23, 9, 34, 18, 3, 27, 15])
    print("b. NumPy 1D array:", numbers)
    print("   mean =", numbers.mean())
    print("   sum =", numbers.sum())
    reshaped = numbers.reshape(2, 5)
    print("   reshaped to 2x5:\n", reshaped)
    print()

    # c. Two arrays, element-wise arithmetic (+, -, *, /)
    array_a = np.array([10, 20, 30, 40, 50])
    array_b = np.array([1, 2, 3, 4, 5])
    print("c. Element-wise arithmetic:")
    print("   array_a =", array_a)
    print("   array_b =", array_b)
    print("   a + b =", array_a + array_b)
    print("   a - b =", array_a - array_b)
    print("   a * b =", array_a * array_b)
    print("   a / b =", array_a / array_b)


def pandas_examples():
    """d. & e. Build a DataFrame and filter rows."""
    # d. DataFrame from a dictionary: at least 4 columns, 5 rows
    student_data = {
        "Name": ["Henry", "Peter", "Steve", "Vicky", "Sarah"],
        "Reg_No": ["S001", "S002", "S003", "S004", "S005"],
        "Marks": [78, 45, 62, 39, 91],
        "Course": ["BICS", "DIT", "DCS", "BIT", "DCYS"],
    }
    students_df = pd.DataFrame(student_data)
    print("d. Student DataFrame:")
    print(students_df)
    print()

    # e. Filter rows where marks > 50
    passing_students = students_df[students_df["marks"] > 50]
    print("e. Students with marks > 50:")
    print(passing_students)

    return students_df


def matplotlib_examples(students_df):
    """f. & g. Bar chart of marks and a line graph trend, saved as PNG."""
    # f. Bar chart: students' names vs marks
    plt.figure()
    plt.bar(students_df["name"], students_df["marks"], color="steelblue")
    plt.title("Student Marks")
    plt.xlabel("Student Name")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig("student_marks_bar_chart.png")
    plt.close()
    print("f. Bar chart saved as student_marks_bar_chart.png")

    # g. Line graph showing a trend (e.g. weekly attendance numbers)
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    attendance = [120, 135, 128, 140, 150]
    plt.figure()
    plt.plot(days, attendance, marker="o", color="green")
    plt.title("Weekly Attendance Trend")
    plt.xlabel("Day")
    plt.ylabel("Number of Students Present")
    plt.tight_layout()
    plt.savefig("weekly_attendance_trend.png")
    plt.close()
    print("g. Line graph saved as weekly_attendance_trend.png")


def main():
    numpy_examples()
    print()
    students_df = pandas_examples()
    print()
    matplotlib_examples(students_df)


if __name__ == "__main__":
    main()
