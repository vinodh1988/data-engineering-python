def printPersonDetails(**kwargs):#kwargs is a dictionary
    for key, value in kwargs.items():
        print(f"{key}: {value}")


printPersonDetails(sno=101, name="John Doe", age=30, weight=75.5, city="New York", skills=["Python", "Java", "C++"])    