"""
Here,
Case-2: How to pass values to variables present inside the function

Functions with arguments
- Functions with positional or keyword arguments
- Functions with only positional arguments
- Functions with only keyword arguments

3-ways to pass values to variables present inside the function
1-way: we can either pass only values OR we can pass argument_name and values
    - Functions with positional or keyword arguments
2-way: we can RESTRICT pass only values
    - Functions with only positional arguments
3-way: we can RESTRICT to pass argument_name and values
    - Functions with only keyword arguments
"""

print("""
1-way: we can either pass only values OR we can pass argument_name and values
    - Functions with positional or keyword arguments
""")
print("-"*20)
# ---------------

# name and company are called positional or keyword arguments
def employee(name, company):
    print("Employee name", name)
    print("Employee company", company)
    return {"name": name, "company":company}

# OPTION-1: We can pass only values
received_value = employee("emp-1", "comp-1")
print("received_value", received_value)

# OPTION-2: We can pass argument_name and values
received_value = employee(name="emp-1", company="comp-1")
print("received_value", received_value)

print("#"*40, end="\n\n")
#################################

print("""
2-way: we can RESTRICT pass only values
    - Functions with only positional arguments
""")
print("-"*20)
# ---------------

# / -> is just syntax to tell this function is ONLY positional argument function
# / -> is counted as an argument, So, below function is having only 2 arguments
# / -> we are not passing any values to /

# name and company are called only positional arguments
def employee(name, company, /):
    print("Employee name", name)
    print("Employee company", company)
    return {"name": name, "company":company}

# OPTION-1: We can pass only values
received_value = employee("emp-1", "comp-1")
print("received_value", received_value)

# OPTION-2 WILL NOT WORK
# OPTION-2: We can pass argument_name and values
# received_value = employee(name="emp-1", company="comp-1")
# print("received_value", received_value)

print("#"*40, end="\n\n")
#################################

print("""
3-way: we can RESTRICT to pass argument_name and values
    - Functions with only keyword arguments
""")
print("-"*20)
# ---------------

# * -> is just syntax to tell this function is ONLY keyword argument function
# * -> is counted as an argument, So, below function is having only 2 arguments
# * -> we are not passing any values to *

# name and company are called keyword arguments
def employee(*, name, company):
    print("Employee name", name)
    print("Employee company", company)
    return {"name": name, "company":company}

# OPTION-1 WILL NOT WORK
# OPTION-1: We can pass only values
# received_value = employee("emp-1", "comp-1")
# print("received_value", received_value)

# OPTION-2: We can pass argument_name and values
received_value = employee(name="emp-1", company="comp-1")
print("received_value", received_value)

print("#"*40, end="\n\n")
#################################