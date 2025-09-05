"""
Functions with variable arguments
    1. Functions with variable positional arguments
    2.Functions with variable keyword arguments
"""

print("1. Functions with variable positional arguments")
print("-"*20)
# ---------------

def add(*a):
    print("Received all values and keeping in tuple :", a)
    return sum(a)

add_result = add()
print("add_result", add_result)

add_result = add(10, 20, 30, 40)
print("add_result", add_result)

print("#"*40, end="\n\n")
#################################

print("2.Functions with variable keyword arguments")
print("-"*20)
# ---------------

def employee_profile(**a):
    print("Received all values and keeping in dictionary :", a)

employee_profile()
employee_profile(name="emp-1")
employee_profile(name="emp-2", email="emp2@email", phone=12345)

print("#"*40, end="\n\n")
#################################