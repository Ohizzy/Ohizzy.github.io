# INSTRUCTIONS
# You should define a function named number_pattern that takes a single parameter n (representing a positive integer).
# number_pattern should use a for loop.
# number_pattern(n) should return a string containing all integers from 1 through n, inclusive, 
# separated by spaces. For example, number_pattern(4) should return the string 1 2 3 4.
# If the argument passed to the function is not an integer value, the function should return Argument must be an integer value.
# If the argument passed to the function is less than 1, the function should return Argument must be an integer greater than 0.

# MY IMPLEMENTATION
def number_pattern(n):
    result = ""
    if not (isinstance(n, int)):
        return "Argument must be an integer value."
    elif n < 1:
        return "Argument must be an integer greater than 0."
    else:
        for num in range(n):
            result = result + str(num + 1) + " "
    return result.strip()

# ------------------------- GEMINI FEEDBACK & RECOMMENDATION -------------------------
# Feedback:
# Your current implementation works for standard integer inputs, which is a great start. However, there is one classic Python edge-case bug hiding in your type check, plus a few ways to make the code cleaner, faster, and more Pythonic.

# 1. The Hidden Bug: Booleans Are Integers in Python
# In Python, bool is a subclass of int (True is treated as 1, and False is treated as 0).
# If someone calls number_pattern(True), isinstance(True, int) returns True! Your function would return "1" instead of "Argument must be an integer value."
# If someone calls number_pattern(False), it would return "Argument must be an integer greater than 0." instead of "Argument must be an integer value."

#2. Minor Cleanups
# Avoid range(n) with num + 1: Use range(1, n + 1) so the loop variable directly represents the number you want.
# Drop the else: block (Guard Clauses): Since your if and elif statements already return, you don't need an else:. Flattening the indentation makes the function easier to read.
# Initialize result after validation: There's no need to allocate result = "" in memory if the input is going to fail validation immediately.
# Avoid repeated string concatenation in loops: Because Python strings are immutable, result = result + ... creates a brand-new string on every iteration. Collecting items in a list and joining them at the end with " ".join(...) is both faster and avoids needing .strip().

# Option A (Closest to original implementation - making use of for loop)
def number_pattern(n):
    if not isinstance(n, int) or isinstance(n, bool):
        return "Argument must be an integer value."
    if n < 1:
        return "Argument must be an integer greater than 0."

    numbers = []
    for num in range(1, n + 1):
        numbers.append(str(num))
    return " ".join(numbers)

# Option B (More Pythonic implementation)
def number_pattern(n):
    if not isinstance(n, int) or isinstance(n, bool):
        return "Argument must be an integer value."
    if n < 1:
        return "Argument must be an integer greater than 0."

    return " ".join(str(num) for num in range(1, n + 1))

# TESTING
print(number_pattern(4))
