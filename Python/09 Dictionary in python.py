# DEFINITION: A dictionary is a BUILT-IN DATA TYPE in Python that stores data in KEY-VALUE PAIRS. 
# Each key has one value attached to it.
word_meaning = {"cat": "a small animal"}   # one key-value pair

print("One key-value pair:", word_meaning)

#Rules for creating a dictionary:
#   - Write the pairs inside CURLY BRACES { }
#   - Write each pair as  key : value   (a COLON between them)
#   - Separate different pairs with COMMAS
#   - A key must be IMMUTABLE (it cannot change after it is created)
#   - Allowed as keys    : string, integer, float, boolean, tuple
#   - NOT allowed as keys: list, dictionary (they are mutable)
#   -Using a list or dictionary as a key gives: TypeError: unhashable type
#   - A value can be of any data type, including another dictionary, list, or tuple.

student = {"name": "Ruwaifa",
           "age": 19,
           "is_student": True,
           "CGPA": 8.4,
           "subjects": ["Python", "Java", "C++"],
           "topics": ("dict","sets","tuples")}  

print("Multiple key-value pairs:", student)

valid_keys = { "college": "ABC University",  # string
               1: "one",                     # integer
               3.14: "pi",                   # float
               True: "yes",                  # boolean
               (1, 2): "tuple_key"}          # tuple

print("Valid keys:", valid_keys)

# PROPERTIES OF A DICTIONARY

# 1. UNORDERED   : there is no index (0, 1, 2 ...), so we find values using KEYS
# 2. MUTABLE     : we can change, add and remove key-value pairs after creating it
# 3. NO DUPLICATE KEYS : a key can appear only once (a repeated key overwrites the old value)

# ACCESSING VALUES

# Instead of an index, we use the KEY inside square brackets
# SYNTAX: dictionary_name[key]  
print("Accessing a value of a key:", student["name"])
print("Accessing a value of a key:", student["subjects"])

# If we use a key that does not exist, Python gives a KeyError
# print(student["city"])   # KeyError: 'city'

# CHANGING AND ADDING VALUES

# To change the value of an existing key, we use the same syntax as accessing it
student["name"] = "Mohammad Ruwaifa"   # changing the value of an existing key

print("After changing the value of a key", student)

# To add a new key-value pair, we use the same syntax as accessing it
student["city"] ="Nagpur"

print("After adding a new key-value pair", student)
# Assigning to an existing key does NOT create a duplicate, it OVERWRITES the old value

# EMPTY DICTIONARY
# Empty curly braces { } create an empty dictionary
empty_dict = {}
print("Empty dictionary:", empty_dict, "Type:", type(empty_dict))

empty_dict["new_key"] = "new_value"   # adding a new key-value pair to an empty dictionary

print("After adding a new key-value pair to an empty dictionary:", empty_dict)

# NESTED DICTIONARY
# DEFINITION: A dictionary stored as the VALUE of a key inside another dictionary

nested = {
    "name": "Mohammad Ruwaifa",
    "subjects": {          # a dictionary inside a dictionary
        "physics": 97,
        "chemistry": 95,
        "math": 94
    }
}

print("Whole nested dictionary:", nested)

print("Only subjects:", nested["subjects"])

# To go deeper, use one square bracket after another: outer_key -> inner_key

print("Chemistry marks:", nested["subjects"]["chemistry"])

# DICTIONARY METHODS
# 1. keys() method: returns ALL the keys of the dictionary
print("Keys:", nested.keys())

# Type casting: convert the result into a list using list()
print("List of keys:", list(nested.keys()))

# len() of a dictionary gives the number of key-value pairs
print("Length of the dictionary:", len(nested))

# 2. values() method: returns ALL the values of the dictionary
print("Values:", nested.values())

print("List of values:", list(nested.values()))

# 3. items() method: returns ALL the key-value pairs, each pair as a TUPLE (key, value)
print("Items:", nested.items())

pairs = list(nested.items())   # convert to a list to access pairs by index

print("First pair:", pairs[0])

# 4. get(key) method: returns the value of the key
# dictionary_name[key] gives an ERROR if the key is missing
# dictionary_name.get(key) returns None if the key is missing (no error)
print("Using []:", nested["name"])

print("Using get():", nested.get("name"))

print("get() with a missing key:", nested.get("city"))

# 5. update() method: adds new key-value pairs to the dictionary
nested.update({"city": "Delhi"})

print("After update:", nested)

# Several pairs can be added at once
nested.update({"age": 16, "country": "India"})

print("After updating more pairs:", nested)

# If the key already exists, update() OVERWRITES its value
nested.update({"name": "Neha Kumar"})

print("After overwriting name:", nested["name"])


# PRACTICE QUESTION 1

# Store the following word meanings in a dictionary:
# table -> "a piece of furniture", "list of facts and figures"
# cat   -> "a small animal"
# 'table' has TWO meanings, so we store its value as a LIST

word_meanings = {
    "cat": "a small animal",
    "table": ["a piece of furniture", "list of facts and figures"]
}

print("Word meanings:", word_meanings)

# PRACTICE QUESTION 2

# Enter the marks of three subjects from the user and store them in a dictionary.
# Start with an empty dictionary and add the subjects one by one.

marks = {}   # subject name is the KEY, marks is the VALUE

marks["physics"] = int(input("Enter marks of physics: "))
marks["chemistry"] = int(input("Enter marks of chemistry: "))
marks["math"] = int(input("Enter marks of math: "))

print("Marks:", marks)
