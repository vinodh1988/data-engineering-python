def add(*args): # args is a tuple of all arguments
    sum = 0
    for num in args:
        sum += num
    return sum

print(f"Sum of 1, 2, 3, 4, 5 is: {add(1, 2, 3, 4, 5)}")
print(f"Sum of 10, 20 is: {add(10, 20  )}")
print(f"Sum of 7, 14, 21, 28 is: {add(7, 14, 21, 28)}")
print(f"Sum of no numbers is: {add()}")
print(f"Sum of 1,2 is: {add(1,2)} ")