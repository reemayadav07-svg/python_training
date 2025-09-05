"""
Conditional statement 'if'
"""

print("Using only 'if'")
print("-"*20)
# ---------------

x = 10

if x == 10:
    print("statement-1")
    print("statement-2")
    print("statement-3")
    print("statement-4")
    print("statement-5")

if x > 10:
    print("statement-6")
    print("statement-7")
    print("statement-8")
    print("statement-9")
    print("statement-10")

if x < 10:
    print("statement-11")
    print("statement-12")
    print("statement-13")
    print("statement-14")
    print("statement-15")

print("#"*40, end="\n\n")
#################################

print("Using only 'if-elif' block")
print("-"*20)
# ---------------

x = 10

if x == 10:
    print("statement-1")
    print("statement-2")
    print("statement-3")
    print("statement-4")
    print("statement-5")

elif x > 10:
    print("statement-6")
    print("statement-7")
    print("statement-8")
    print("statement-9")
    print("statement-10")

elif x < 10:
    print("statement-11")
    print("statement-12")
    print("statement-13")
    print("statement-14")
    print("statement-15")

print("#"*40, end="\n\n")
#################################


print("Using only 'if-elif-else' block")
print("-"*20)
# ---------------

x = 10

if x == 10:
    print("statement-1")
    print("statement-2")
    print("statement-3")
    print("statement-4")
    print("statement-5")

elif x > 10:
    print("statement-6")
    print("statement-7")
    print("statement-8")
    print("statement-9")
    print("statement-10")

else:
    print("statement-11")
    print("statement-12")
    print("statement-13")
    print("statement-14")
    print("statement-15")

print("#"*40, end="\n\n")
#################################
print("if-block with str/list/tuple etc")
print("-"*20)
# ---------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5", "emp-6"]
print("my_list", my_list, end="\n\n")

if "emp-3" in my_list:
    print("Employee 3 is in list")


my_string = "Python"
print("my_string", my_string, end="\n\n")

if "th" in my_list:
    print("substring 'th' found in my_string")

print("#"*40, end="\n\n")
#################################

print("if-block with dictionary")
print("-"*20)
# ---------------

my_dictionary = {"emp-1": "Python", "emp-2": "Java"}
print("my_dictionary", my_dictionary, end="\n\n")

# >>> my_dictionary.keys()
# dict_keys(['emp-1', 'emp-2'])
if "emp-1" in my_dictionary.keys():
    print("Key 'emp-1' found")

# >>> my_dictionary.values()
# dict_values(['Python', 'Java'])
if "Java" in my_dictionary.values():
    print("Value 'Java' found")

# >>> my_dictionary.items()
# dict_items([('emp-1', 'Python'), ('emp-2', 'Java')])
# >>>
if  ('emp-2', 'Java') in my_dictionary.items():
    print("Key 'emp-2 and values java' found")

print("#"*40, end="\n\n")
#################################
print("'continue-statement': skip iteration")
print("-"*20)
# ---------------

my_list = [1, 2, 3, 2, 4, 2, 5, 2, 6]
print("my_list", my_list, end="\n\n")

# We want value other than 2
for i in my_list:
    if i == 2:
        print("Got value 2, so going to skip iteration")
        continue
    print("Value of i is:", i)


print("#"*40, end="\n\n")
#################################
print("Complete list of builtins")
print("-"*20)
# ---------------

print(dir(__builtins__))

print("#"*40, end="\n\n")
#################################

# ---------------
# Example-1
# ---------------
# >>> # About range() function
# >>> # feature-1
# >>> list(range(10))
# [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# >>> list(range(1, 10))
# [1, 2, 3, 4, 5, 6, 7, 8, 9]
# >>> list(range(1, 10, 2))
# [1, 3, 5, 7, 9]
# >>>
#################################

print("iterate using index")
print("-"*20)
# ---------------

my_list = [1, 2, 3, 2, 4, 2, 5, 2, 6]
print("my_list", my_list, end="\n\n")

for i in range(0, len(my_list)):
    print("Value of i is:", my_list[i])

print("#"*40, end="\n\n")
#################################

print("iterate alternate")
print("-"*20)
# ---------------

my_list = [1, 2, 3, 2, 4, 2, 5, 2, 6]
print("my_list", my_list, end="\n\n")

for i in my_list[::2]:
    print("Value of i is:", i)

# no-start-index: indicates from the beginning,
# no-end-index: indicates till end
# step=2

print("#"*40, end="\n\n")
