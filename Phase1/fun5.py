def printPerson(sno, name, age, weight, city, skills):
    print(f"S.No: {sno}")
    print(f"Name: {name}")  # Accessing value by key
    print(f"Age: {age}")    # Accessing value by key
    print(f"Weight: {weight}")  # Accessing value by key
    print(f"City: {city}")      # Accessing value by key
    print(f"Skills: {', '.join(skills)}")  # Accessing list value by key

printPerson(sno=101, name="John Doe", age=30, weight=75.5, city="New York", skills=["Python", "Java", "C++"])