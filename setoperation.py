set={35,36,366,366,67,67,36,1,2,3}
print(f"Set Elements: {set}")  # Displaying set elements
print(f"Length of set: {len(set)}")  # Length of the set
print(f"Is 36 in set? {'Yes' if 36 in set else 'No'}")  # Membership test
set.add(100)  # Adding an element
print(f"Set after adding 100: {set}")
set.remove(67)  # Removing an element
print(f"Set after removing 67: {set}")
for item in set:
    print(f"Item: {item}, Type: {type(item)}")
sorted_set = sorted(set)  # Sorting the set  - returns a list
print(f"Sorted Set Elements: {sorted_set}")