"""
Variable Scopes:

1. Local Scope
2. Enclosed Scope
3. Global Scope
4. Builtin Scope
"""

print("Local Scope")
print("-"*20)
# ---------------

def my_function():
    a = 10 # Local Scope: We can access within this function only
    print("Value of a:", a)

my_function()

print("#"*40, end="\n\n")
#################################

print("2. Enclosed Scope")
print("-"*20)
# ---------------

def my_function():
    a = 10
    def inner_function():
        nonlocal a # It refers outer function variable 'a'
        print("Value of a in inner_function:", a)
    inner_function()

my_function()

print("#"*40, end="\n\n")
#################################
print("3. Global Scope")
print("-"*20)
# ---------------

course = "python" # GLOBAL scope, we can access anywhere/any-block in this program

def my_function():
    global course
    print("Accessing course in my_function:", course)
    def inner_function():
        global course
        print("Accessing course in inner_function:", course)
    inner_function()

my_function()

print("#"*40, end="\n\n")
#################################

# ---------------
# 4. Builtin Scope
# ---------------
# If variables/functions/classes which we are accessing
# not present in local, enclosed and global
# then it will look in builtins
#################################

print("Is it required to use 'nonlocal/global' keyword while accessing? YES")
print("-"*20)
# ---------------

# Case-1: We can read global variable
name = "XYZ"
def my_function():
    print("Name:", name)

# Case-2: We can't change global variable value if we are not using 'global' keyword
name = "XYZ"
def my_function():
    global name
    name = "ABC"
    print("Name:", name)


my_function()
print("Name:", name)

print("#"*40, end="\n\n")
#################################