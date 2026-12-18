# DEFINITION: A for loop goes through (TRAVERSES) a sequence one element at a time. It is used for SEQUENTIAL TRAVERSAL
# SYNTAX:
# for variable in sequence:
#     statements
# - "for" and "in" are RESERVED KEYWORDS
# - the variable automatically gets ONE element of the sequence in each iteration
# - use a for loop to go through a list, a string, etc.
# - use a while loop when you have an iterator and a stopping condition

# FOR LOOP WITH A LIST

numbers = [1, 2, 3, 4, 5]

for value in numbers:
    print("Value:", value)

vegetables = ["potato", "brinjal", "lady finger", "cucumber"]

for vegetable in vegetables:
    print("Vegetable:", vegetable)

# FOR LOOP WITH A STRING

word = "Ruwaifa"

for character in word:
    print("Character:", character)

# FOR LOOP WITH ELSE

# DEFINITION: The OPTIONAL else block runs AFTER the loop finishes normally
# SYNTAX:
# for variable in sequence:
#     statements
# else:
#     statements
# - else does NOT run if the loop is stopped by break

for character in word:
    print("Else example:", character)
else:
    print("End")    # runs after all characters are printed

# Search for the character "a" and break when it is found
for character in word:
    if character == "a":
        print("a found")
        break

    print("Break example:", character)
else:
    print("End")    # NOT printed, because the loop was stopped by break

# RANGE FUNCTION

# DEFINITION: range() returns a SEQUENCE of numbers
# SYNTAX: range(start, stop, step)
# - start is OPTIONAL: the default is 0, and start is INCLUDED
# - stop is COMPULSORY: stop is NOT INCLUDED
# - step is OPTIONAL: the default is 1 (it can be NEGATIVE to count backwards)

# range(stop): from 0 up to stop - 1
for i in range(5):
    print("range(5):", i)    # 0, 1, 2, 3, 4

# range(start, stop): from start up to stop - 1
for i in range(2, 10):
    print("range(2, 10):", i)    # 2 to 9

# range(start, stop, step): increase by step every time
for i in range(2, 10, 2):
    print("range(2, 10, 2):", i)    # 2, 4, 6, 8

# Even numbers from 2 to 10
for i in range(2, 11, 2):
    print("Even number:", i)    # 2, 4, 6, 8, 10

# Odd numbers from 1 to 10
for i in range(1, 11, 2):
    print("Odd number:", i)    # 1, 3, 5, 7, 9

# PASS STATEMENT

# DEFINITION: pass is a NULL statement, it does NOTHING
# SYNTAX: pass
# - a loop cannot be left empty, so pass is used as a PLACEHOLDER for future code
# - pass is different from continue: pass does nothing, continue skips the rest of the iteration

for i in range(5):
    pass

print("Loop with pass is done")

# PRACTICE QUESTION 1

# Print the elements of the following list using a loop.
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# No index is needed, the variable gets each element directly

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

for element in nums:
    print("Element:", element)

# PRACTICE QUESTION 2

# Search for a number x in a list using a loop and print its index.
# - there is no index in this loop, so we create a separate index variable and increase it every time
# - break stops the loop after the FIRST match (without break, it would also print index 10)

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49]

x = 49

index = 0

for element in nums:
    if element == x:
        print("Found at index:", index)    # 6
        break

    index += 1

print("End of search")

# PRACTICE QUESTION 3

# Print the numbers from 1 to 100.
# stop value is NOT INCLUDED, so we write 101

for i in range(1, 101):
    print("Number:", i)

# PRACTICE QUESTION 4

# Print the numbers from 100 to 1.
# The step is NEGATIVE (-1), so the numbers decrease. Stop is 0 because it is NOT INCLUDED

for i in range(100, 0, -1):
    print("Reverse number:", i)

# PRACTICE QUESTION 5

# Print the multiplication table of a number n.
# stop value is 11 so that 10 is INCLUDED

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# PRACTICE QUESTION 6

# Find the sum of the first n natural numbers (1 to n).
# stop value is n + 1 so that n is INCLUDED

n = 5

total = 0

for i in range(1, n + 1):
    total += i

print("Total sum:", total)    # 15

# PRACTICE QUESTION 7

# Find the factorial of a number n.
# FACTORIAL of n = 1 * 2 * 3 * ... * n
# Start factorial at 1 (NOT 0, because anything multiplied by 0 is 0)

n = 5

factorial = 1

for i in range(1, n + 1):
    factorial *= i

print("Factorial of 5:", factorial)    # 120
