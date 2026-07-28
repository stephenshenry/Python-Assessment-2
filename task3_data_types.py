"""Python Data Types """


def main():
    # a. Integer variable, confirm type with type()
    student_count = 45
    print("a. Integer example")
    print("   student_count =", student_count)
    print("   type(student_count) =", type(student_count))
    print()

    # b. Float variable, perform arithmetic
    average_marks = 72.5
    bonus_marks = 2.25
    total_marks = average_marks + bonus_marks
    print("b. Float example")
    print("   average_marks =", average_marks)
    print("   bonus_marks =", bonus_marks)
    print("   average_marks + bonus_marks =", total_marks)
    print()

    # c. Boolean variable, used in a conditional expression
    has_paid_fees = True
    print("c. Boolean example")
    if has_paid_fees:
        print("   Access granted: fees have been paid.")
    else:
        print("   Access denied: fees are outstanding.")
    print()

    # d. String variable: concatenation, slicing, len()
    first_name = "Henry"
    last_name = "Otieno"
    full_name = first_name + " " + last_name  # concatenation
    print("d. String example")
    print("   full_name =", full_name)
    print("   full_name[0:5] (slicing) =", full_name[0:5])
    print("   len(full_name) =", len(full_name))
    print()

    # e. List with at least 5 elements: append(), remove(), indexing
    fruits = ["mango", "banana", "apple", "orange", "pineapple"]
    print("e. List example")
    print("   original list:", fruits)
    fruits.append("guava")
    print("   after append('guava'):", fruits)
    fruits.remove("banana")
    print("   after remove('banana'):", fruits)
    print("   indexing fruits[0]:", fruits[0])
    print()

    # f. Tuple: demonstrate immutability by attempting a modification
    coordinates = (36.8219, -1.2921)  # (longitude, latitude) example
    print("f. Tuple example")
    print("   coordinates =", coordinates)
    try:
        coordinates[0] = 40.0  # this will raise a TypeError
    except TypeError as error:
        print("   Cannot modify tuple, caught error:", error)
    print()

    # g. Set with duplicate values: duplicates are removed automatically
    campus_blocks = {"A", "B", "C", "A", "B", "D"}
    print("g. Set example")
    print("   campus_blocks (duplicates removed) =", campus_blocks)
    print()

    # h. Dictionary with at least 3 key-value pairs: access, add, delete
    student = {
        "name": "Henry Otieno",
        "reg_no": "BSC-001-2022",
        "course": "Computer Science",
    }
    print("h. Dictionary example")
    print("   original dictionary:", student)
    print("   access student['name']:", student["name"])
    student["year_of_study"] = 4  # add a new key-value pair
    print("   after adding 'year_of_study':", student)
    del student["reg_no"]  # delete a key
    print("   after deleting 'reg_no':", student)
    print()

    # i. Type casting: convert between int, float, str using
    #    int(), float(), str()
    text_number = "15"
    number_as_int = int(text_number)       # str -> int
    number_as_float = float(number_as_int)  # int -> float
    number_as_str = str(number_as_float)   # float -> str
    print("i. Type casting example")
    print("   text_number (str):", text_number, type(text_number))
    print("   number_as_int:", number_as_int, type(number_as_int))
    print("   number_as_float:", number_as_float, type(number_as_float))
    print("   number_as_str:", number_as_str, type(number_as_str))


if __name__ == "__main__":
    main()
