person={
    "sno":101,
    "name":"John Doe",
    "age":30,
    "weight":75.5,
    "city":"New York"
}

person["skills"]=["Python","Java","C++"]  # Adding a new key-value pair
print(f"Name: {person['name']}")  # Accessing value by key
print(f"Age: {person['age']}")    # Accessing value by key
print(f"Weight: {person['weight']}")  # Accessing value by key
print(f"City: {person['city']}")      # Accessing value by key
print(f"Skills: {', '.join(person['skills'])}")  # Accessing list value by key

print(f"Keys: {list(person.keys())}")    # Getting all keys
print(f"Values: {list(person.values())}")  # Getting all values

for key, value in person.items():
    print(f"Key: {key}, Value: {value}, Type of Value: {type(value)}")

for key in person:
    print(f"Key: {key}, Value: {person[key]}")

