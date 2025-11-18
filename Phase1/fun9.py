def funouter():
    print("Inside outer function")
    
    def funinner():
        print("Inside inner function")
    
    return funinner


funouter()()

x=30

def modifyx():
    global x
    x=50 # local variable
    print(f"Value of x inside function: {x}")
   

modifyx()
print(f"Value of x outside function: {x}")