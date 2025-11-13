listx = [1,"two",3.0,True,"five",6,False,7.7]
print(f"Third Element: {listx[2]}")  # Accessing element at index 2
print(f"Length of listx: {len(listx)}")  # Length of the list
listx.append("eight")  # Adding an element to the end
print(f"List after appending: {listx}")
listx.remove(3.0)  # Removing an element
print(f"List after removing 3.0: {listx}")
listx.insert(2, "inserted")  # Inserting an element at index 2
print(f"List after inserting at index 2: {listx}")

for item in listx:
    print(f"Item: {item}, Type: {type(item)}")