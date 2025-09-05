"""
Why Object?

In this section, 2 terms
1. Encapsulation: To keep DATA and METHODS(functionalities) together
2. Abstraction: We are writing methods for providing abstraction to end-user of that class,
        where end-user need to know what each method is doing, NO-NEED-TO-KNOW how each
        method is implemented

Idea of object is to provide encapsulation and abstraction
"""

print("DATA present in object_a/cubicle_a of type str class")
print("-"*20)
# ---------------

cubicle_a = "Hello"
print(cubicle_a)

print("#"*40, end="\n\n")
#################################

print("METHODS present in object_a/cubicle_a of type str class")
print("-"*20)
# ---------------

print(dir(cubicle_a))

print("#"*40, end="\n\n")
#################################

print("DATA present in object_b/cubicle_b of type str class")
print("-"*20)
# ---------------

cubicle_b = "Hi"
print(cubicle_b)

print("#"*40, end="\n\n")
#################################

print("METHODS present in object_b/cubicle_b of type str class")
print("-"*20)
# ---------------

print(dir(cubicle_b))

print("#"*40, end="\n\n")
#################################