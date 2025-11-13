tuplex=(1,35,646,674)
print(f"Third Element: {tuplex[2]}")  # Accessing element at index 2
print(f"Length of tuplex: {len(tuplex)}")  # Length of the tuple
for item in tuplex:
    print(f"Item: {item}, Type: {type(item)}")
print("first three elements:", tuplex[0:3])  # Slicing from index 0 to 2

#tuplex2[2] = 500  # This will raise a TypeError since tuples are immutable
listx=list(tuplex)  # Converting tuple to list
listx[2] = 500  # Modifying the list
print(f"Modified List: {listx}")