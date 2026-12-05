# DEFINITION: A tuple is a BUILT-IN DATA TYPE in Python that stores a set of values but does NOT allow MUTATION (changing) 
# HOW TO CREATE: exactly like a list, but use PARENTHESES ( ) instead of square brackets [ ].

tuple1 = (1, 2, 3, 4, 5)

print("Tuple:", tuple1)

# Like lists and strings, tuple elements have indexes from 0:
    #   tuple1 = (1, 2, 3, 4, 5)
    #   index :  0  1  2  3  4
    # We can ACCESS (read) any element using tuple_name[index].

print("Accessing the first element of the tuple:", tuple1[0])

print("Accessing the last element of the tuple:", tuple1[-1]) # negative indexing

# length of a tuple can be found using the len() function

print("Length of the tuple:", len(tuple1))

# TUPLES ARE IMMUTABLE SO IF YOY TRY TO CHANGE AN ELEMENT, YOU WILL GET AN ERROR
# Reading a value is allowed:

print("Reading tuple1[0]:", tuple1[0])

#   TUPLE SLICING 
# Slicing in tuples works EXACTLY like in lists and strings:
    #   tuple_name[start : end]
    #   - start is INCLUDED
    #   - end is NOT INCLUDED
    # The result is a smaller tuple (a piece of the original).
    
print("Slicing tuple1[1:4]:", tuple1[1:4])

print('slicing tuple1[:4]:', tuple1[:4])

#TUPLE METHODS
# A tuple has only two important methods: index() and count().
    # (Methods that change data, like append or sort, do not exist for
    # tuples because tuples are immutable.)

    # index() returns the index of the first occurrence of a value in the tuple.

print("index of element 3 in tuple1:", tuple1.index(3)) 

    # count() returns the number of occurrences of a value in the tuple.

tuple2 = (1, 1, 2, 2, 3, 3 ,4, 4 )

print("count of element 4 in tuple2:", tuple2.count(4))


# PRACTICE QUESTIONS:
# 1. Count the number of students with grade "A", "B" in the tuple

Grade = ("A", "B", "A", "C", "B", "A")

print("count of student with A grade :", Grade.count("A"))

print("count of student with Bgrade :", Grade.count("B"))
