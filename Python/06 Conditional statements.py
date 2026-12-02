# Program to demonstrate conditional statements in Python

# Taking input from the user
num = int(input("Enter a number: "))

# Checking whether the number is positive, negative or zero
if num > 0:
    # Executes if the number is greater than zero
    print("The number is positive.")

elif num < 0:
    # Executes if the number is less than zero
    print("The number is negative.")

else:
    # Executes if neither of the above conditions is true
    print("The number is zero.")
