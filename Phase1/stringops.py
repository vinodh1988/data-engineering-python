name="this is a string"
for x in name:
    print(f"Current character: {x}")

print(f"Length of the string: {len(name)}")
print(f"String after converting to uppercase: {name.upper()}")
print(f"first 5 characters: {name[0:5]}")  # Slicing first 5 characters
print(f"Characters from index 3 to 8: {name[3:9]}")  # Slicing from index 3 to 8
print(f"String in reverse: {name[::-1]}")  # Reversing the string
print(f"String after replacing 'is' with 'IS': {name.replace('is', 'IS')}")
print(f"String split into words: {name.split()}")
print(f"character at index 7: {name[7]}")  # Accessing character at index 7

multi_line_string="""This is a
line that spans
line threee
lines."""

print(multi_line_string)