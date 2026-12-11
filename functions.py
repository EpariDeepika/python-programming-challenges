"""Examples of defining and calling functions."""

def add(first, second):
    """Return the sum of two numbers."""
    return first + second


def factorial(number):
    """Return the factorial of a non-negative integer."""
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Sum:", add(a, b))

n = int(input("Enter a non-negative integer for factorial: "))
try:
    print("Factorial:", factorial(n))
except ValueError as error:
    print(error)
