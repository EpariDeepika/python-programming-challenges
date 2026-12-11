"""Practice common list and string operations."""

fruits = ["apple", "banana", "mango"]
print("Original list:", fruits)

new_fruit = input("Add a fruit: ").strip()
if new_fruit:
    fruits.append(new_fruit)

print("Updated list:", fruits)
print("Number of fruits:", len(fruits))
print("Sorted list:", sorted(fruits))

sentence = input("\nEnter a sentence: ")
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Character count (including spaces):", len(sentence))
print("Words:", sentence.split())
print("Reversed sentence:", sentence[::-1])
