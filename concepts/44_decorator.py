"""
Example to implement Design Patterns

Decorator Design Patterns: If we are writing 2 or more functions
and in those functions, some code/logic is common then instead of writing
same code/logic in every function, we can keep than common-code/logic
in separate function and reuse in all other functions.
"""

print("WITHOUT using decorator")
print("-"*20)
# ---------------

def add(a, b):
    print("Result is:")
    print(a+b)
    print("End of the result", end="\n\n")

def sub(a, b):
    print("Result is:")
    print(a-b)
    print("End of the result", end="\n\n")


add(2, 3)
sub(2, 3)

print("#"*40, end="\n\n")
#################################

print("USING decorator: PARTIAL IMPLEMENTATION")
print("-"*20)
# ---------------

def my_decorator(my_function): # my_function= sub
    # def wrapper(*args, **kwargs):
    def decorated_function(x, y): # x=10, y=20
        print("Result is:")
        my_function(x, y) # sub(10,20)
        print("End of the result", end="\n\n")
    return decorated_function

def add(a, b):
    print(a+b)

nested_function_reference = my_decorator(add)
# nested_function_reference will be having reference to decorated_function
nested_function_reference(10, 20)

def sub(a, b):
    print(a-b)

nested_function_reference = my_decorator(sub)
# nested_function_reference will be having reference to decorated_function
nested_function_reference(10, 20)


print("#"*40, end="\n\n")
#################################

print("USING decorator: FINAL IMPLEMENTATION: Example-1")
print("-"*20)
# ---------------

def my_decorator(my_function): # my_function= sub
    # def wrapper(*args, **kwargs):
    def decorated_function(x, y): # x=10, y=20
        print("Result is:")
        my_function(x, y) # sub(10,20)
        print("End of the result", end="\n\n")
    return decorated_function

@my_decorator
def add(a, b):
    print(a+b)

add(10, 20)

# @my_decorator will take care of executing below 2 steps
# nested_function_reference = my_decorator(add)
# nested_function_reference(10, 20)

@my_decorator
def sub(a, b):
    print(a-b)

sub(10, 20)

# @my_decorator will take care of executing below 2 steps
# nested_function_reference = my_decorator(sub)
# nested_function_reference(10, 20)


print("#"*40, end="\n\n")
#################################

print("USING decorator: FINAL IMPLEMENTATION: Example-2")
print("-"*20)
# ---------------

def my_decorator(my_function): # my_function= sub
    # def wrapper(*args, **kwargs):
    def decorated_function(*a, **b): # a=(10,20, 30), b={}
        # a = all positional values will be stored here in tuple
        # b = all keyword arguments will be stored here in dictionary
        print("Result is:")
        # my_function(a[0], a[1], a[1])
        my_function(*a) # UNPACKING, automatically it will put individual values like my_function(10,20,30)
        print("End of the result", end="\n\n")
    return decorated_function

@my_decorator
def add(a, b):
    print(a+b)

add(10, 20)

# @my_decorator will take care of executing below 2 steps
# nested_function_reference = my_decorator(add)
# nested_function_reference(10, 20)

@my_decorator
def sub(a, b):
    print(a-b)

sub(10, 20)

# @my_decorator will take care of executing below 2 steps
# nested_function_reference = my_decorator(sub)
# nested_function_reference(10, 20)

@my_decorator
def mul(x, y, z):
    print(x*y*z)

mul(10, 20, 30)

# @my_decorator will take care of executing below 2 steps
# nested_function_reference = my_decorator(sub)
# nested_function_reference(10, 20)

print("#"*40, end="\n\n")
#################################