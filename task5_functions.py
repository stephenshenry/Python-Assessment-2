""" Functions in Python """


visitor_count = 0


def demonstrate_builtin_functions():
    """a. Demonstrate at least 3 built-in functions."""
    numbers = [4, 1, 9, 2, 7]
    print("a. Built-in functions:")
    print("   len(numbers) =", len(numbers))
    print("   max(numbers) =", max(numbers))
    print("   sorted(numbers) =", sorted(numbers))


def calculate_area(length, width):
    """b. User-defined function that returns the area of a rectangle."""
    return length * width


def greet(name, greeting="Hello"):
    """c. Function with a default parameter value."""
    return f"{greeting}, {name}!"


def sum_all(*args):
    """d. Function that accepts *args and sums a variable number
    of arguments."""
    total = 0
    for value in args:
        total += value
    return total


def increment_visitor_count():
    """f. Modify the global visitor_count using the 'global' keyword."""
    global visitor_count
    visitor_count += 1  # this updates the global variable, not a copy


def main():
    # a. Built-in functions
    demonstrate_builtin_functions()
    print()

    # b. calculate_area(length, width)
    room_area = calculate_area(5, 4)
    print("b. calculate_area(5, 4) =", room_area)
    print()

    # c. Default parameter values, called with and without defaults
    print("c. Default parameters:")
    print("  ", greet("Henry"))                # uses default greeting
    print("  ", greet("Henry", "Welcome"))      # overrides default
    print()

    # d. *args to sum a variable number of arguments
    print("d. sum_all(1, 2, 3) =", sum_all(1, 2, 3))
    print("   sum_all(4, 5, 6, 7, 8) =", sum_all(4, 5, 6, 7, 8))
    print()

    # e. Lambda function to square a number, used with map() on a list
    square = lambda x: x * x
    values = [1, 2, 3, 4, 5]
    squared_values = list(map(square, values))
    print("e. Lambda + map():")
    print("   values =", values)
    print("   squared_values =", squared_values)
    print()

    # f. Variable scope: local vs global
    # global variable used to demonstrate scope and the 'global' keyword.
    print("f. Scope demonstration:")
    print("   visitor_count before calls:", visitor_count)

    def show_local_scope():
        # This variable only exists inside this inner function (local).
        local_message = "I only exist inside show_local_scope()"
        print("  ", local_message)

    show_local_scope()

    increment_visitor_count()
    increment_visitor_count()
    print("   visitor_count after two increments (global updated):",
          visitor_count)


if __name__ == "__main__":
    main()
