# DEFINITION: A while loop repeats a block of code AS LONG AS its condition is True
# SYNTAX:
# while condition:
#     statements
# - "while" is a RESERVED KEYWORD
# - the loop stops when the condition becomes False

# HOW A WHILE LOOP WORKS

# Example: print Hello 5 times
count = 1

while count <= 5:
    print("Hello")
    count += 1

print("Final count:", count)    # 6

# FLOW OF A LOOP
# - STEP 1: check the condition
# - STEP 2: run the statements (the work)
# - STEP 3: update the variable
# - then go back to STEP 1. The loop stops when the condition is False
# - the variable that controls the loop is called the ITERATOR (example: i)
# - one round of the loop is called one ITERATION

# DIFFERENT EXAMPLES

# Print numbers from 1 to 5
i = 1

while i <= 5:
    print("Number:", i)
    i += 1

print("Loop ended, i is:", i)    # 6

# Print numbers from 5 to 1 (reverse order)
i = 5

while i >= 1:
    print("Reverse number:", i)
    i -= 1

print("Reverse loop ended, i is:", i)    # 0

# INFINITE LOOP

# - an INFINITE LOOP never stops because its condition is always True
# - it halts the program, so NEVER create it by mistake
# - always DOUBLE CHECK that the condition becomes False at some point

# while True:
#     print("Hello")    # INFINITE LOOP: True is always True

# i = 5
# while i < 6:
#     print(i)
#     i -= 1    # INFINITE LOOP: i keeps decreasing, so it is always less than 6

# BREAK KEYWORD

# DEFINITION: break TERMINATES the loop immediately and comes out of it
# SYNTAX: break

i = 1

while i <= 5:
    print("Break example:", i)

    if i == 3:
        break

    i += 1

print("End of loop")    # prints 1, 2, 3 and then the loop stops

# CONTINUE KEYWORD

# DEFINITION: continue SKIPS the rest of the CURRENT iteration and moves to the NEXT iteration
# SYNTAX: continue
# - break stops the whole loop, continue only skips one iteration

i = 0

while i <= 5:
    if i == 3:
        i += 1
        continue

    print("Continue example:", i)
    i += 1

print("End of loop")    # prints 0, 1, 2, 4, 5 (3 is skipped)

# Print only ODD numbers from 1 to 10 (skip the EVEN numbers)
i = 0

while i < 10:
    i += 1

    if i % 2 == 0:
        continue

    print("Odd number:", i)    # 1, 3, 5, 7, 9

# PRACTICE QUESTION 1

# Print the numbers from 1 to 100.

i = 1

while i <= 100:
    print("Number:", i)
    i += 1

# PRACTICE QUESTION 2

# Print the numbers from 100 to 1.

i = 100

while i >= 1:
    print("Reverse number:", i)
    i -= 1

# PRACTICE QUESTION 3

# Print the multiplication table of a number n.
# Logic: n stays the same, the iterator i goes from 1 to 10, and we print n * i

n = int(input("Enter a number: "))

i = 1

while i <= 10:
    print(n, "x", i, "=", n * i)
    i += 1

# PRACTICE QUESTION 4

# Print the elements of the following list using a loop.
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# TRAVERSING means visiting every element of a list one by one
# - the INDEX is the variable that changes: it starts at 0 and goes up to len(nums) - 1

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

idx = 0

while idx < len(nums):
    print("Element:", nums[idx])
    idx += 1

# PRACTICE QUESTION 5

# Search for a number x in a list using a loop and print its index.
# LINEAR SEARCH: check the elements ONE BY ONE until the value is found
# - without break, the loop keeps searching and would also print index 10
# - with break, the loop stops after the FIRST match

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 36]

x = 36

idx = 0

while idx < len(nums):
    if nums[idx] == x:
        print("Found at index:", idx)    # 5
        break

    idx += 1

print("End of search")

# PRACTICE QUESTION 6

# Find the sum of the first n natural numbers (1 to n).
# Logic: start total at 0 and add i to it in every iteration

n = 5

total = 0

i = 1

while i <= n:
    total += i
    i += 1

print("Total sum:", total)    # 15

# PRACTICE QUESTION 7

# Find the factorial of a number n.
# FACTORIAL of n = 1 * 2 * 3 * ... * n
# Logic: start factorial at 1 (NOT 0, because anything multiplied by 0 is 0) and multiply by i

n = 5

factorial = 1

i = 1

while i <= n:
    factorial *= i
    i += 1

print("Factorial of 5:", factorial)    # 120
