# DEFINITION: A list is a BUILT-IN DATA TYPE in Python that stores a set of values in a single variable
# SYNTAX: list_name = [value1, value2, value3, ...]

marks = [90, 80, 70, 60, 50]

print("Marks List:", marks)

# INDEXING AND LENGTH OF A LIST
# Like strings, every list element has an INDEX (position number)

print("element at index 0:", marks[0])

print("element at index 1:", marks[1])

print("element at index 2:", marks[2])

# To get the length of a list, we use the len() function

print("Length of the list:", len(marks))

# A list can contain elements of different data types

mixed_list = [1, "Hello", 3.14, True]

print("Mixed list:", mixed_list)

# STRINGS VS LISTS

# A string is IMMUTABLE, meaning it cannot be changed after it is created.
# A list is MUTABLE, meaning it can be changed after it is created.

student = ["Ruwaifa", 19, "Male", "Learning python"]

print("before changing the list:", student)

student[0] = "Mohammad Ruwaifa"

print("after changing the list:", student)

# LIST SLICING

# DEFINITION: Slicing means taking a piece of a list. The piece iscalled a SUBLIST
# SYNTAX: list_name[start : end]
#- start index is INCLUDED
#- end index is NOT INCLUDED (we stop just before it)

# Normal slice: index 1 up to (not including) index 4
print("marks[1:4]   =", marks[1:4])     # [94, 76, 63]

# Missing START -> Python starts from index 0 automatically
print("marks[:4]    =", marks[:4])      # [85, 94, 76, 63]

# Missing END -> Python goes to the last element automatically
print("marks[1:]    =", marks[1:])      # [94, 76, 63, 48]

# NEGATIVE INDEXES: the last element is -1, then -2, -3 ...
# Same rule: start included, end NOT included.
print("marks[-3:-1] =", marks[-3:-1])   # [76, 63]

# LIST METHODS

# 1. append() method: adds an element to the end of the list
number  = [1, 2, 3, 4]

print("Before append:", number)

number.append(5)

print("After append:", number)

# 2. insert() method: adds an element at a specific index
number.insert(2, 10)  # insert 10 at index 2

print("After insert:", number)

# 3. sort() method: sorts the list in ascending order
number.sort()

print("After sort:", number)

letters = ["d", "e", "a", "c", "b"]

letters.sort()

print("Letters sorted :", letters)   

letters.sort(reverse=True) #reverse =True sorts the list in descending order

print("Letters sorted in reverse order:", letters)

# 4. reverse() method: reverses the order of the list

number.reverse()

print("After reverse:", number)

# 5. remove(value): deletes the FIRST occurrence of the VALUE 

number.remove(4)

print("After remove:", number)

 # 6. pop(index): deletes the element at a PARTICULAR INDEX.

number.pop(2)

print("After pop:", number)

# 7. copy() method: creates a copy of the list

new_number = number.copy()

print("New number list:", new_number)

# 8. count(value): counts the number of occurrences of a value in the list

count = number.count(5)

print("Count of 5 in number list:", count)


# PRACTICE QUESTIONS 1

# Ask the user for their three favourite MOVIES and store them in a list. Then print the list.

MOVIES = []

MOVIES.append(input("Enter your first favourite movie: "))

MOVIES.append(input("Enter your second favourite movie: "))

MOVIES.append(input("Enter your third favourite movie: "))

print("Your favourite movies are:", MOVIES)

# PRACTICE QUESTIONS 2

# check if the element in the list are a palindrome or not.
# A palindrome is a word that reads the same forwards and backwards.

palindrome_list = [1,2,3,2,1]

duplicate_list = palindrome_list.copy() # Creating a copy of the list to compare with the reversed list

palindrome_list.reverse() # Reversing the original list

if duplicate_list == palindrome_list: # Checking if the original list is the same as the reversed list

    print("The list is a palindrome.")

else: # If the original list is not the same as the reversed list, then it is not a palindrome
    print("The list is not a palindrome.")
