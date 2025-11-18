# Python uses try,else raise, except, finally keywords for exception handling

try:
    num1 = int(input("Enter numerator: "))
    num2 = int(input("Enter denominator: "))
    result = num1 / num2
except ZeroDivisionError as e:
    print(f"Error: {e}")
    print("Denominator cannot be zero.")
except ValueError as e:
    print(f"Error: {e}")
    print("Please enter valid integers.")
except Exception as e:
    print(f"An error occurred: {e}")

else:
    print(f"The result is: {result}") # executed if no exception occurs
finally:
    print("Execution completed.")