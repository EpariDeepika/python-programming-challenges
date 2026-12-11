"""Practice for loops and while loops."""

limit = int(input("Print multiplication table up to which number? "))

print("\nMultiplication table of", limit)
for multiplier in range(1, 11):
    print(f"{limit} x {multiplier} = {limit * multiplier}")

print("\nCountdown:")
count = 5
while count > 0:
    print(count)
    count -= 1
print("Go!")
