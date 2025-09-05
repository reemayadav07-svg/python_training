"""
Just cross-check, anything  is present inside each empty cubicle/object
which we created.
"""

print("Writing our own class")
print("-"*20)
# ---------------

class Employee:
    pass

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


print("DATA: What data present inside each empty cubicle/object?")
print("-"*20)
# ---------------

print("Inside CLASS OBJECT:", Employee)
print("Inside INSTANCE OBJECT:", e1)
print("Inside INSTANCE OBJECT:", e2)

print("#"*40, end="\n\n")
#################################

print("METHODS: What methods present inside each empty cubicle/object?")
print("-"*20)
# ---------------

print("Inside CLASS OBJECT:", dir(Employee), sep="\n", end="\n\n")
print("Inside INSTANCE OBJECT:", dir(e1), sep="\n", end="\n\n")
print("Inside INSTANCE OBJECT:", dir(e2), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
#################################