def fun1(): # function definition
    print("This is fun1 from fun1.py")

def  greet(name): # function definition
    return f"Hello, {name}!"

def add(a: int, b: int) -> int: # function definition with type hints
    return a + b

fun1()
print(greet("Alice"))
print(f"Sum of 5 and 10 is: {add(5, 10)}")

