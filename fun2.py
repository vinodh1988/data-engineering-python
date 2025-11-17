
def add(a: int, b: int) -> int:
    return a + b


def add(a: int, b: int, c: int) -> int:
    return a + b + c

#print(f"Sum of 5 and 10 is: {add(5, 10)}") # this form will cause an error
print(f"Sum of 5, 10 and 15 is: {add(5, 10, 15)}")