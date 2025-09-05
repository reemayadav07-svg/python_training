"""
How to get objects?
- Answer: using class we can create n number of cubicles/objects

In this section 2 terms
1. CLASS Object
2. INSTANCE Objects
"""
print("Writing our own class")
print("-"*20)
# ---------------

class Employee:
    pass

# About 'pass' keyword
# - 'pass' is dummy keyword
# - use 'pass' keyword to keep any block empty like if-block, for-block etc

# About 'Employee' class
# - 'Employee' class is empty
# - Eventhough it is empty, it is valid class
# - Using any class we can do 3 things
#       1. we can create objects/cubicles
#       2. we can store values inside that object/cubicle
#       3. we can add methods
# - 'Employee' class is empty, so point-1 & point-2 will work
#       point-3 will not work because we didn't add any methods to class

print("#"*40, end="\n\n")
#################################

print("Create 2 objects/cubicles memory location")
print("-"*20)
# ---------------

e1 = Employee()
e2 = Employee()

print("#"*40, end="\n\n")
#################################

# ---------------
# Total we have 3 objects/cubicles in the memory
# ---------------
# 1. CLASS OBJECT: 'Employee': One cubicle/object is getting created in the name of class
#               - This cubicle to store common data
# 2.INSTANCE OBJECTS: e1 & e2 cubicles/objects which we created
#################################