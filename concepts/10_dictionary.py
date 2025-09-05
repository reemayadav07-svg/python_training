"""
Dictionary:
        -- We have option to store multiple values like list of employee names
        -- We can store DUPLICATE values
        -- MANUALLy, we need to provide index to each value. Called KEY/VALUE
"""
print('Dictionary PART-1')
print("Store values")
print("-"*20)
# ---------------

# FOR KEY: Use IMMUTABLE values like int, float, string, tuple
# FOR VALUES: We can store any type of values

my_dictionary = {
    "duration": 5,
    "employees": ["emp-1", "emp-2", "emp-3"],
    "course": "python",
    "trainer": {"fname": "abc", "lname": "xyz"}
}
print(my_dictionary)

print("#"*40, end="\n\n")
#################################

print('Dictionary PART-2')
print("Access each value using KEY")
print("-"*20)
# ---------------

my_dictionary = {
    "duration": 5,
    "employees": ["emp-1", "emp-2", "emp-3"],
    "course": "python",
    "course": "java",
    "trainer": {"fname": "abc", "lname": "xyz"}
}
print("my_dictionary:", my_dictionary, end="\n\n")

print("Duration:", my_dictionary["duration"], end="\n\n")
print("Employees:", my_dictionary["employees"], end="\n\n")
print("Course:", my_dictionary["course"], end="\n\n")
print("Trainer:", my_dictionary["trainer"], end="\n\n")

print("#"*40, end="\n\n")
#################################
print('Dictionary PART-3')
print("Methods present in dictionary class")
print("-"*20)
# ---------------

print(dir(dict))

print("#"*40, end="\n\n")
#################################


print('Dictionary PART-4')
print("ADD/REMOVE/UPDATE")
print("-"*20)
# ---------------

my_dictionary = {
    "duration": 5,
    "course": "python",
}
print("my_dictionary:", my_dictionary, end="\n\n")


# Add/Update: Procedure is same, if key present update else add new
my_dictionary["mode"] = "online"
# OR
another_dictionary = {"mode": "online"}
my_dictionary.update(another_dictionary)
print("Another dictionary:", another_dictionary, end="\n\n")
print("my_dictionary after updating another dictionary:", my_dictionary, end="\n\n")

# Remov
my_dictionary.pop("mode")
print("my-dictionary after removing 'mode':", my_dictionary, end="\n\n")
my_dictionary.popitem() # last item will be removed
print("my-dictionary after removing course:", my_dictionary, end="\n\n")

print("#"*40, end="\n\n")
#################################