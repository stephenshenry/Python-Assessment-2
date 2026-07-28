"""
Task 2: Python Syntax, Zen of Python & PEP 8

This script satisfies the following requirements:
    a. Running `import this` displays:

    >>> import this
The Zen of Python, by Tim Peters

Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way to do it.
Although that way may not be obvious at first unless you're Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea.
Namespaces are one honking great idea -- let's do more of those!
>>> 

    Principles include:

       1. "Simple is better than complex" - when more than one way
          exists to solve a problem, the simpler, more readable
          solution should be preferred over a clever but complicated
          one, because simple code is easier to maintain and debug.

       2. "Readability counts" - code is read far more often than it
          is written, so it should be written in a way that is clear
          and easy for other developers (or your future self) to
          understand at a glance.

    b. This file follows PEP 8 conventions: 4-space indentation,
       descriptive lower_snake_case names, and lines kept at or below
       79 characters.
    c. included in the assignment below
    d. included in the assignment below
    e. included in the assignment below
"""

def main():
    """Demonstrate PEP 8 style and basic variable assignments."""

    # d. & e. snake_case variable names, three+ assignments below.
    student_name = "Henry Otieno"      # a string variable
    student_age = 24                   # an integer variable
    course_units_passed = 8            # another integer variable

    # A fourth assignment, just to be thorough.
    is_final_year_student = True       # a boolean variable

    # Simple output block, indented with 4 spaces as PEP 8 requires.
    print("Student Details")
    print("---------------")
    print("Name:", student_name)
    print("Age:", student_age)
    print("Units passed:", course_units_passed)
    print("Is final year student:", is_final_year_student)


# Standard PEP 8 style entry point guard.
if __name__ == "__main__":
    main()
