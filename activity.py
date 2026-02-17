import math

# Prompt the user for input and calculate sqrt
try:
    number = float(input("Enter a number: "))
    if number >= 0:
        print(f"The square root is {math.sqrt(number)}")
    else:
        print("Use cmath for negative numbers.")
except ValueError:
    print("Invalid input.")
