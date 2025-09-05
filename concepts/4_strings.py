"""
Strings:
        -- We have option to store text data like name, email-id, address, word, sentence, paragraph
        -- Automatically index number will be assigned to each character
"""
print("Strings PART-1")
print("How to store values")
print("-"*20)
# ---------------

a = 'PERSON'
b = "PERSON'S"
c = """PERSON'S HEIGHT IS XYZ" (" represents inch)"""
d = '''PERSON'S HEIGHT IS XYZ" (" represents inch)'''
e = 'PERSON\'S' # put \ to all single quotes present in our data

# print(a, b, c, d, e, end="\n\n") # default sep=ONE-SPACE, put ONE-SPACE between each values

# print(a, b, c, d, e, sep="XYZ", end="\n\n")

print(a, b, c, d, e, sep="\n", end="\n\n")


print("#"*40, end="\n\n")
#################################

print("Strings PART-2")
print("How to store values")
print("-"*20)
# ---------------

my_file_path_1 = "C:\newfolder\test.py"
# In string few characters with \ has special meaning
# example: \n -> it will replace with newline
# example: \t -> it will replace with tab-space

my_file_path_2 = r"C:\newfolder\test.py"
# r-> rawstring: No Special meaning for characters with \

my_file_path_3 = repr(my_file_path_1)

# NOTE:
# -While creating string put 'r' in the beginning to make it raw string
# -use repr() to convert strings which is already created

print("my_file_path_1:", my_file_path_1, sep="\n", end="\n\n")
print("my_file_path_2:", my_file_path_2, sep="\n",  end="\n\n")
print("my_file_path_3:", my_file_path_3,  sep="\n", end="\n\n")

print("#"*40, end="\n\n")
#################################
print("Strings PART-3")
print("How to store values")
print("-"*20)
# ---------------

x = 10
y = 20
my_string = f"Value x is {x} and y is {y}"
# f-> format
# f-> replaces {variable_name} with value
print(my_string)

print("#"*40, end="\n\n")
#################################
print("Strings PART-4")
print("Indexes: We have index number to each character")
print("Total 4 things we can do with index number")
print("1st thing we can do with index number is, we can access individual characters")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer examples in 5_strings.xlsx
print("0th character using positive index:", my_string[0])
print("0th character using negative index:", my_string[-8])

# print("100th character using positive index:", my_string[100]) # ERROR

print("#"*40, end="\n\n")
#################################
print("Strings PART-5")
print("Indexes: We have index number to each character")
print("Total 4 things we can do with index number")
print("2nd thing is: We can get substring")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer examples in 5_strings.xlsx
print("substring from index-1 to 6 using positive index:", my_string[1:6])
print("substring from index-1 to 6 using negative index:", my_string[-7:-2], end="\n\n")
# character specied at end-index 6, will be excluded in the substring
# if we want 6 as well then mention 7 as end index

print("substring from index-1 to END using positive index:", my_string[1:])
print("substring from index-1 to END using negative index:", my_string[-7:], end="\n\n")

print("substring from BEGINNING to 6 using positive index:", my_string[:6])
print("substring from BEGINNING to 6 using negative index:", my_string[:-2], end="\n\n")

print("#"*40, end="\n\n")
#################################

print("Strings PART-6")
print("Indexes: We have index number to each character")
print("Total 4 things we can do with index number")
print("3rd thing is: We can skip characters")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer examples in 5_strings.xlsx
print("substring from index-1 to 6 using positive index with default step value=1:", my_string[1:6])
print("substring from index-1 to 6 using negative index with default step value=1:", my_string[-7:2], end="\n\n")
# step=1, which means, from index-1 to 6, give me every character

print("substring from index-1 to 6 using positive index with step value=1:", my_string[1:6:1])
print("substring from index-1 to 6 using negative index with step value=1:", my_string[-7:-2:1], end="\n\n")
# step=1, which means, from index-1 to 6, give me every character

print("substring from index-1 to 6 using positive index with default step value=2:", my_string[1:6:2])
print("substring from index-1 to 6 using negative index with default step value=2:", my_string[-7:-2:2], end="\n\n")
# step=2, which means, from index-1 to 6, give me every 2nd character

print("substring from index-1 to 6 using positive index with default step value=3:", my_string[1:6:3])
print("substring from index-1 to 6 using negative index with default step value=3:", my_string[-7:-2:3], end="\n\n")
# step=3, which means, from index-1 to 6, give me every 3rd character

print("#"*40, end="\n\n")
#################################
print("Strings PART-7")
print("Indexes: We have index number to each character")
print("Total 4 things we can do with index number")
print("4th thing is: We can traverse in reverse order")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Example to understand reverse order
# index-6 to 1
# STRICTLY We need to follow below 3 steps
# STEP_1: start index should be 6
# STEP_2: end index should be 1
# STEP_3: step value should be negative, in this case -1
# IMPORTANT: If we miss any step then we will get EMPTY string

# Refer examples in 5_strings.xlsx
print("substring from index-6 to 1 using positive index with step value= -1:", my_string[6:1:-1])
print("substring from index-6 to 1 using negative index with step value= -1:", my_string[-2:-7:-1], end="\n\n")
# start-index=6, this character will be included in the substring
# end-index=1, this character will be excluded in the substring
# step va;ue=-1, which means, from 6 to 1, give me every character in reverse direction

print("substring from index-6 to 1 using positive index with step value= -2:", my_string[6:1:-2])
print("substring from index-6 to 1 using negative index with step value= -2:", my_string[-2:-7:-2], end="\n\n")
# start-index=6, this character will be included in the substring
# end-index=1, this character will be excluded in the substring
# step va;ue=-2, which means, from 6 to 1, give me every 2nd character in reverse direction

print("#"*40, end="\n\n")
#################################
print("Inside 'str' class")
print("-"*20)
# ---------------

print(dir(str))

print("#"*40, end="\n\n")
#################################

print("DATA present in cubicle-a/object-a")
print("-"*20)
# ---------------

cubicle_a = "Hi" # str("Hi")
print(cubicle_a)

print("#"*40, end="\n\n")
#################################

print("METHODS present in cubicle-a/object-a")
print("-"*20)
# ---------------

print(dir(cubicle_a))

print("#"*40, end="\n\n")
#################################


print("DATA present in cubicle-b/object-b")
print("-"*20)
# ---------------

cubicle_b = "Hello" # str("Hello")
print(cubicle_b)

print("#"*40, end="\n\n")
#################################

print("METHODS present in cubicle-b/object-b")
print("-"*20)
# ---------------

print(dir(cubicle_b))

print("#"*40, end="\n\n")
#################################

print("DATA present in cubicle-c/object-c")
print("-"*20)
# ---------------

cubicle_c = "Hi Hello" # str("Hi Hello")
print(cubicle_c)

print("#"*40, end="\n\n")
#################################

print("METHODS present in cubicle-c/object-c")
print("-"*20)
# ---------------

print(dir(cubicle_c))

print("#"*40, end="\n\n")
#################################

print("Convert to upper case")
print("-"*20)
# ---------------

my_string = "wel come"
upper_case = my_string.upper()
print("upper_case:", upper_case)

print("#"*40, end="\n\n")
#################################