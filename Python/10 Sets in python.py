# DEFINITION: A set is a BUILT-IN DATA TYPE in Python that stores a collection of UNORDERED and UNIQUE values in a single variable
# SYNTAX: set_name = {value1, value2, value3, ...}
# - UNORDERED: no index and no fixed order (so the printed order can differ on your screen)
# - UNIQUE: every item appears only once
# - the set is MUTABLE (we can add and remove items), but each item must be IMMUTABLE

collection = {1, 2, 3, 4}

print("Set:", collection)
print("Type:", type(collection))    # <class 'set'>

words = {"hello", "world", "python"}

print("Words:", words)

# VALUES ALLOWED IN A SET

# - items must be IMMUTABLE (the value can never change)
# - ALLOWED: integer, float, string, boolean
# - NOT ALLOWED: list, dictionary (they are MUTABLE)
# - a set stores each value using its HASH VALUE, and a list can change later, so it has no fixed hash value
# - "unhashable type" = a value that can change = NOT allowed

allowed = {5, 2.9, "abc", True}

print("Allowed items:", allowed)

# bad = {1, [2, 3]}    # TypeError: unhashable type: 'list'

# DUPLICATES, NO ORDER AND LENGTH

# - duplicate values are IGNORED (stored only once, no error)
# - len() counts only the UNIQUE items

numbers = {1, 2, 2, 2, "hello", "world", "world", 4}

print("Set:", numbers)
print("Length:", len(numbers))    # 5 (unique values: 1, 2, 'hello', 'world', 4)

# EMPTY SET

# - empty curly braces { } create an EMPTY DICTIONARY, NOT a set
# - to create an EMPTY SET, use set()

not_a_set = {}

print("Type of {}:", type(not_a_set))    # <class 'dict'>

empty = set()

print("Type of set():", type(empty))    # <class 'set'>
print("Empty set:", empty)    # set()

# SET METHODS

# 1. add() method: adds ONE element to the set (a duplicate is ignored)
collection = set()

collection.add(1)
collection.add(2)
collection.add(2)

print("After add:", collection)    # {1, 2}

collection.add("hello")

print("After adding a string:", collection)

# collection.add([1, 2])    # TypeError: unhashable type: 'list'

# 2. remove() method: removes the given element from the set
numbers = {1, 2, 3}

print("Before remove:", numbers)

numbers.remove(1)

print("After remove:", numbers)    # {2, 3}

# numbers.remove(7)    # KeyError: 7 (the element must exist in the set)

# 3. clear() method: removes ALL elements, the set becomes empty
collection = {1, 2, "hello"}

print("Length before clear:", len(collection))    # 3

collection.clear()

print("Length after clear:", len(collection))    # 0

# 4. pop() method: removes and returns a RANDOM element (a set has no order)
# - each run may remove a different element
collection = {"hello", "world", "coding", "python"}

print("Before pop:", collection)
print("Popped element:", collection.pop())
print("After pop:", collection)

# 5. union() method: combines two sets and returns a NEW set with all the UNIQUE values
# - the original sets are NOT changed
set1 = {1, 2, 3}
set2 = {3, 4, 5}

print("set1:", set1)
print("set2:", set2)
print("Union:", set1.union(set2))    # {1, 2, 3, 4, 5}
print("set1 after union:", set1)    # {1, 2, 3}

# 6. intersection() method: returns a NEW set with only the COMMON values (present in BOTH sets)
set1 = {1, 2, 3}
set2 = {3, 4, 5}

print("Intersection:", set1.intersection(set2))    # {3}

# PRACTICE QUESTION 1

# Students take different subjects. Each subject needs ONE classroom.
# Find the total number of classrooms needed for:
# python, java, c++, python, javascript, java, python, java, c++, c
# Logic: number of classrooms = number of UNIQUE subjects

subjects = {"python", "java", "c++", "python", "javascript", "java", "python", "java", "c++", "c"}

print("Unique subjects:", subjects)
print("Classrooms needed:", len(subjects))    # 5

# CASE MATTERS: "c++" and "C++" are DIFFERENT strings
print("Length of {'c++', 'C++'}:", len({"c++", "C++"}))    # 2

# PRACTICE QUESTION 2

# Figure out a way to store 9 and 9.0 as SEPARATE values in a set.
# Problem: Python treats 9 and 9.0 as the SAME value, so the set keeps only ONE of them

values = {9, 9.0}

print("{9, 9.0}:", values)    # {9}
print("Length of {8, 8.0}:", len({8, 8.0}))    # 1

# Solution: store one of them as a STRING ("9.0" is different from 9)

solution = {9, "9.0"}

print("Solution:", solution)
print("Length of solution:", len(solution))    # 2
