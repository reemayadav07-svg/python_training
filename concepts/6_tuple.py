"""
Tuples:
        -- We have option to store multiple values like list of employee names
        -- We can store DUPLICATE values
        -- Automatically index number will be assigned to each values
"""
print("Tuple PART-1")
print("Store values")
print("-"*20)
# ---------------

# any type of values we can keep
my_tuple = (10, 12.5, "python", "java", (100, 200))
print(my_tuple)

print("#"*40, end="\n\n")
#################################

print("Tuple PART-2")
print("Indexing is similar to strings")
print("-"*20)
# ---------------

# any type of values we can keep
my_tuple = (10, 12.5, "python", "java", (100, 200))
print("my_tuple:", my_tuple, end="\n\n")

print("0th element:", my_tuple[0])
print("1st element:", my_tuple[1])
print("2nd element:", my_tuple[2])
print("3rd element:", my_tuple[3])
print("4th element:", my_tuple[4])

print("#"*40, end="\n\n")
#################################

print("Tuple PART-3")
print("Methods present in 'tuple' class")
print("-"*20)
# ---------------

print(dir(my_tuple))
# OR
# print(dir(tuple))

print("#"*40, end="\n\n")
#################################

print("Tuple PART-4")
print("count and index method")
print("-"*20)
# ---------------

my_tuple = (10, 12.5, "python","python","python","python", "java", (100, 200))
print("my_tuple:", my_tuple, end="\n\n")

count_of_python = my_tuple.count("python") # 4
print("count_of_python:", count_of_python, end="\n\n")

index_of_python = my_tuple.index("python") # 1st occurance, 2
print("index_of_python:", index_of_python, end="\n\n")

print("#"*40, end="\n\n")
#################################