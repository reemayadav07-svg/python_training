"""
Generator: Instead of keeping multiple values in list/tuple etc.
we can generate each value whenever it is required using function.

We want to process multiple values one by one. If we want to process one by one then
we can also write function to produce one value at a time, instead of keeping
all values in list/tuple etc. Which saves memory
"""
print("WITHOUT using generator")
print("-"*20)
# ---------------

def my_square_function(my_list):
    result = []
    for i in my_list:
        result.append(i*i)
    return result


L = [10, 20, 30, 40, 50]
print("Value of L:", L, end="\n\n")

squared_list = my_square_function(L)
print("Value of squared_list:", squared_list, end="\n\n")

# BUT my final requirement is to print each squared value using for-loop
for item in squared_list:
    print("Each Squared Value:", item)

print("#"*40, end="\n\n")
#################################

print("USING generator")
print("-"*20)
# ---------------

def my_square_generator_function(my_list):
    for i in my_list:
        yield i*i

L = [10, 20, 30, 40, 50]
print("Value of L:", L, end="\n\n")

squared_generator = my_square_generator_function(L)
print("Value of squared_generator:", squared_generator, end="\n\n")

# BUT my final requirement is to print each squared value using for-loop
for item in squared_generator:
    print("Each Squared Value:", item)

print("#"*40, end="\n\n")
#################################