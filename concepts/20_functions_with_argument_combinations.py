"""
Functions with arguments combination
"""
"""
We need to follow below order, 
if we want to combine all type of arguments in one function

1st put all positional arguments

then 

put variable positional argument

then

put keyword arguments

then

put variable keyword arguments
"""
print("positional and keyword arguments")
print("-"*20)
# ---------------

def add(a, b, *, c, d):
    return a + b + c + d

# before *, all arguments are positional
# After *, all arguments are keyword

add_result = add(10, 20, c=30, d=40)
print(add_result)

print("#"*40, end="\n\n")
#################################

print("positional, variable positional and keyword arguments")
print("-"*20)
# ---------------

def add(a, b, *c, d, e):
    return a + b + sum(c) + d + e

# before *c, all arguments are positional
# After *c, all arguments are keyword

add_result = add(10, 20, 30, 40, 50, 60, d=30, e=40)
print(add_result)

print("#"*40, end="\n\n")
#################################

print("variable positional and variable keyword arguments")
print("-"*20)
# ---------------

def add(*a, **b):
    print("Value of a is", a)
    print("Value of a is", b)

add()
add(10, 20, 30, 40, 50, 60, d=30, e=40)

print("#"*40, end="\n\n")
#################################