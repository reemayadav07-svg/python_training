"""
2 Cases
Case-1: How to access values outside the function
Case-2: How to pass values to variables present inside the function

Here, we will discuss
Case-1: How to access values outside the function
"""

# NOTE: to access values outside the function, we need to follow below steps
# Step-1: use 'return-statement' inside the function to specify values to return
# Step-2: Assign function call to some variable, so that return value will be stored
#           on that variable

print("Function with SINGLE return value")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Employee name", name)
    print("Employee company", company)
    # Step-1: use 'return-statement' inside the function to specify values to return
    return name

# Step-2: Assign function call to some variable, so that return value will be stored
#           on that variable
received_value = employee()
print("received_value", received_value)

print("#"*40, end="\n\n")
#################################

print("Function returning multiple values: TUPLE")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Employee name", name)
    print("Employee company", company)
    # Step-1: use 'return-statement' inside the function to specify values to return
    return (name, company)

# Step-2: Assign function call to some variable, so that return value will be stored
#           on that variable
received_value = employee()
print("received_value", received_value)

print("#"*40, end="\n\n")
#################################

print("Function returning multiple values: LIST")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Employee name", name)
    print("Employee company", company)
    # Step-1: use 'return-statement' inside the function to specify values to return
    return [name, company]

# Step-2: Assign function call to some variable, so that return value will be stored
#           on that variable
received_value = employee()
print("received_value", received_value)

print("#"*40, end="\n\n")
#################################

print("Function returning multiple values: DICTIONARY")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Employee name", name)
    print("Employee company", company)
    # Step-1: use 'return-statement' inside the function to specify values to return
    return {"name": name, "company":company}

# Step-2: Assign function call to some variable, so that return value will be stored
#           on that variable
received_value = employee()
print("received_value", received_value)

print("#"*40, end="\n\n")
#################################