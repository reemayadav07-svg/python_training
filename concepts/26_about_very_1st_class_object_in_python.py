"""
About builtin class 'object'
- 'object' class is very 1st class in python
- 'object' class is having some basic methods implemented which
    is required for each and every class to work
- Example
    __new__ : This method is constructing the object, so CONSTRUCTOR
    __init__: This method is initializing the object, so INITIALIZER
    and many other methods

- by default, when we create any class, whatever there in 'object' class
will come to each and every class which we create: INHERITANCE
"""

print("Inside 'object' class'")
print("-"*20)
# ---------------

print(dir(object))

print("#"*40, end="\n\n")
#################################

print("So, we can write class in 2 ways")
print("1-way to write class")
print("-"*20)
# ---------------

class Employee:
    pass

print("1-WAY: WITHOUT specifying 'object' class name")
print("#"*40, end="\n\n")
#################################

print("So, we can write class in 2 ways")
print("2nd-way to write class")
print("-"*20)
# ---------------

class Employee(object):
    pass

print("2nd-WAY: specifying 'object' class name", end="\n\n")
print("So, both the classes are same, both are inherited from object class")
print("#"*40, end="\n\n")
#################################