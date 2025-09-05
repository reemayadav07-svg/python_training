"""
Functions: If we want to rewrite/copy-paste same code more than one time
then instead of rewrite/copy-paste, we can keep that code in a block and reuse it
"""

print("WITHOUT using functions")
print("-"*20)
# ---------------

a = 10
b = 20
result = a + b
print(result)

a = 10
b = 20
result = a + b
print(result)

a = 10
b = 20
result = a + b
print(result)

a = 10
b = 20
result = a + b
print(result)

a = 10
b = 20
result = a + b
print(result)

print("#"*40, end="\n\n")
#################################

print("USING functions")
print("-"*20)
# ---------------

# Function Definition
def my_function():
    a = 10
    b = 20
    result = a + b
    print(result)

# Function Call
my_function()
my_function()
my_function()
my_function()
my_function()
my_function()

print("#"*40, end="\n\n")
#################################