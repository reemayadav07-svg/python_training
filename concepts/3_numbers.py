"""
Numbers:
        -- We have option to store numbers like 10, 12.5 etc
"""

print("Number Example")
# print("--------------")
print("-"*20)
# ---------------

a = 10
# Internally it will create ONE object/cubicle of 'int' class in the memory and store values 10 inside that object
b = 12.5
# Internally it will create ONE object/cubicle of 'float' class in the memory and store values 12.5 inside that object
c = a + b
# Internally it will create ONE object/cubicle of 'float' class in the memory and store values 22.5 inside that object
print("Value of a is:", a)
print("Value of b is:", b)
print("Value of c is:", c)

# 'end' is related to print-function
# default value of end is one \n, which means, after printing all values put one \n at the end
print("#"*40, end="\n\n")
#################################