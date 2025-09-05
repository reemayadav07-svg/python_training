"""
for-loop: use this to iterate any collection like list, tuple etc
"""

print("Iterate string")
print("-"*20)
# ---------------

my_string = "Python"
print("my_string", my_string, end="\n\n")

# for provide_any_variable_name in provide_any_collection

for i in my_string:
    print("Value of i is:", i)

print("#"*40, end="\n\n")
#################################

print("Iterate list/tuple etc")
print("-"*20)
# ---------------

my_list = [1, 2, 3]
print("my_list", my_list, end="\n\n")

for i in my_list:
    print("Value of i is:", i)

print("#"*40, end="\n\n")
#################################

print("Iterate dictionary")
print("-"*20)
# ---------------

my_dictionary = {"key1": "value1", "key2": "value2"}
print("my_dictionary", my_dictionary, end="\n\n")

for key in my_dictionary: # iterate keys
    print("key is:", key)
    print("value is:", my_dictionary[key], end="\n\n")
    
print("#"*40, end="\n\n")
#################################
print("'break-statement': manually end for-loop")
print("-"*20)
# ---------------

my_list = [1, 2, 3]
print("my_list", my_list, end="\n\n")

for i in my_list:
    print("Value of i is:", i)
    if i == 2:
        print("Got value 2, so manually ending for-loop using 'break-statement'")
        break

print("#"*40, end="\n\n")
#################################

print("Check are there any even number in the list")
print("print FOUND or NOT FOUND")
print("-"*20)
# ---------------

my_list = [1, 3, 5, 2, 7, 5]
print("my_list", my_list, end="\n\n")

my_flag = 0
for i in my_list:
    if i%2 == 0:
        print("FOUND Even no:", i)
        my_flag = 1
        break

if my_flag == 0:
    print("NOT FOUND")

print("#"*40, end="\n\n")
#################################

print("using 'for-else' block")
print("Check are there any even number in the list")
print("print FOUND or NOT FOUND")
print("-"*20)
# ---------------

# for-loop will be having 'else' block
my_list = [1, 3, 5, 3, 7, 5]
print("my_list", my_list, end="\n\n")

for i in my_list:
    if i%2 == 0:
        print("FOUND Even no:", i)
        break
else:
    print("NOT FOUND")


#1. after for-loop, else block will execute
#2. 'break' will come out from for & else both

print("#"*40, end="\n\n")
#################################