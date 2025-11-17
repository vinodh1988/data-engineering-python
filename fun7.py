def original():
    print("This is the original function.")

copy=original
copy()  # This will call the original function

def fun1(): # function definition
    print("This is fun1 from fun1.py")

def fun2(): # function definition
    print("This is fun2 from fun2.py")

def fun3(): # function definition
    print("This is fun3 from fun3.py")

listfun=[fun1, fun2, fun3]
for f in listfun:
    f()  # Calling each function in the list