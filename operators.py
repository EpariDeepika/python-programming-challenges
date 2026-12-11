"""Practice arithmetic and comparison operators."""

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))

print("Addition:", first + second)
print("Subtraction:", first - second)
print("Multiplication:", first * second)

if second != 0:
    print("Division:", first / second)
    print("Floor division:", first // second)
    print("Remainder:", first % second)
else:
    print("Division is not possible because the second number is zero.")

print("First number is greater:", first > second)
print("Numbers are equal:", first == second)
