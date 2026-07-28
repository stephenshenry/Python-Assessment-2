"""Control Structures - Selection & Looping"""


def classify_grade(marks):
    """a. Classify a student's grade (A, B, C, D, F) from marks."""
    if marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    else:
        grade = "F"
    return grade


def loop_through_fruits():
    """b. Iterate over a list of 5 fruits and print each one."""
    fruits = ["mango", "banana", "apple", "orange", "pineapple"]
    print("b. Fruits list:")
    for fruit in fruits:
        print("  -", fruit)


def print_even_numbers():
    """c. Even numbers from 1 to 10:"""
    print("c. Even numbers from 1 to 10:")
    for number in range(2, 11, 2):
        print(" ", number)


def demonstrate_break_and_continue():
    """d. Demonstrate break and continue inside a loop."""
    print("d. break and continue example:")
    print("   Searching for the first multiple of 7 up to 50,")
    print("   skipping odd numbers along the way...")
    for number in range(1, 51):
        if number % 2 != 0:
            continue  # skip odd numbers, go to next iteration
        if number % 7 == 0:
            print("   Found first even multiple of 7:", number)
            break  # stop the loop once we find it


def print_multiplication_table():
    """e. Nested loop to print a 3x3 multiplication table (grid)."""
    print("e. 3x3 multiplication table:")
    for row in range(1, 4):
        line = ""
        for col in range(1, 4):
            product = row * col
            line += str(product).rjust(4)
        print(line)


def main():
    # a. if-elif-else grade classifier, tested with sample marks input
    sample_marks = 76
    print("a. Marks:", sample_marks, "-> Grade:",
          classify_grade(sample_marks))
    print()

    # b. for loop over fruits
    loop_through_fruits()
    print()

    # c. while loop for even numbers
    print_even_numbers()
    print()

    # d. break and continue demonstration
    demonstrate_break_and_continue()
    print()

    # e. nested loop multiplication table
    print_multiplication_table()


if __name__ == "__main__":
    main()
