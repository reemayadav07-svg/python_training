"""
Handling Exceptions:
When we run the program, if any line is having error then program will terminate on that line (abruptly)
This we can handle using exceptions-handling
"""

# print("WITHOUT handling exceptions")
# print("-"*20)
# # ---------------
#
# a = 10
# b = 0
# result = a/b
# print("result =", result)
#
# print("#"*40, end="\n\n")
# #################################

print("Handling Exceptions")
print("-"*20)
# ---------------

try:
    pass
    # keep code in this block
    # if any error comes, it will not terminate, instead it will send control to except-block
    # if no-error, it will skip except block
except:
    pass
    # Here we will write code to take care of error occurred in try block

print("#"*40, end="\n\n")
#################################

print("Handling Exceptions with example")
print("-"*20)
# ---------------

try:
    a = 10
    b = 0
    result = a/b
    print("result =", result)
except:
    print("Reached except-block")
    print("Here we will write code to solve error occurred in try-block")

print("#"*40, end="\n\n")
#################################
# ---------------
# How exceptions handling works?
# ---------------
# - If we want to handle exception using try-except block then
#   we need to have exception class for each and every type of error
#
# - if we don't have exception class for each and every type of error
#   then we CAN'T handle using try-except block, Eventhough code is
#   present inside try-except-block, program will terminate abruptly
#
# - Few exception classes are present in builtins
#
# - default 'except' block can handle only exception classes present in builtin
#
# - If we are using library, then most of the libraries will provide exception-classes
#   as well which occurs while using their library
#
# - If exception is not present then we can write our own exception-class
#
# - 'Exception' class is super class for all exception classes.
#   This/any super class can handle subclass exception
#
# - We can specify class name in except-block
#################################
print("We can use total 4 blocks")
print("1) try-block 2) except-block 3) else-block 4) finally-block")
print("-"*20)
# ---------------

try:
    print("Reached try-block")
    print("Opening file handle")
    my_file_handle = open(file=r"D:\some\wrong\file.txt", mode="r")
except ZeroDivisionError:
    print("Reached except-block")
    print("This is ZDE")
except NameError as ne:
    print("Reached except-block")
    print("This is NameError and error message:", ne)
except Exception as e:
    print("Reached except-block")
    print("Here we are handling file open() error like not found, permission error etc")
    print("This is Exception message:", e)
else:
    print("Reached else-block")
    print("Writing to file")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
finally:
    print("Reached finally-block")
    try:
        print("Closing file handle")
        my_file_handle.close()
    except Exception as e:
        print("Not able to close file handle, reason is:", e)

# About 'else-block'
# - if try-block success then execute 'else-block' and skip 'except-block'
# - if try-block failed then execute 'except-block' and skip 'else-block'

# About 'finally-block'
# - finally-block will always execute whether try/except/else success/failed

print("#"*40, end="\n\n")
#################################

print("WITHOUT using 'else-block'")
print("-"*20)
# ---------------

my_flag = 0
try:
    my_file_handle = open(file=r"D:\some\wrong\file.txt", mode="w")
except Exception as e:
    my_flag = 1
    print("Reached except-block")
    print("This is Exception message:", e)

if my_flag == 0:
    try:
        my_file_handle.write("Hi")
        my_file_handle.write("Hello")
    except Exception as e:
        print("Not able write, reason is:", e)

try:
    print("Closing file handle")
    my_file_handle.close()
    my_file_handle.close()
except Exception as e:
    print("Not able to close file handle, reason is:", e)

print("#"*40, end="\n\n")
#################################
print("Example on using exception class from some library")
print("-"*20)
# ---------------

import json
try:
    pass
except json.decoder.JSONDecodeError as e:
    pass

print("#"*40, end="\n\n")
#################################

print("User Defined Exception Class Example-1")
print("-"*20)
# ---------------

# Minimum requirement: it should be subclass of 'Exception' class
# OR if some classes are already subclass of 'Exception' class like all buitin classes,
# we can extend that class as well

class MyError(Exception):
    pass

# Empty-class but valid exception-class
# We can use this class to handle exception using try-except

x = 10
try:
    if x == 10:
        raise MyError("Value here is 10") # super-class i.e Exception class init
    if x > 10:
        raise MyError("Value here is greater than 10")
    if x < 10:
        raise MyError("Value here is less than 10")
except MyError as e:
    print("Reached MyError:", e)

print("#"*40, end="\n\n")
#################################


print("User Defined Exception Class Example-2")
print("-"*20)
# ---------------

# Minimum requirement: it should be subclass of 'Exception' class
# OR if some classes are already subclass of 'Exception' class like all buitin classes,
# we can extend that class as well

class MyError(Exception):
    def debug(self):
        return "How to debug:"

    def help(self):
        return "How to help:"

# Empty-class but valid exception-class
# We can use this class to handle exception using try-except

x = 10
try:
    if x == 10:
        raise MyError("Value here is 10") # super-class i.e Exception class init
    if x > 10:
        raise MyError("Value here is greater than 10")
    if x < 10:
        raise MyError("Value here is less than 10")
except MyError as e:
    print("Reached MyError:", e)
    print("Debug:", e.debug())
    print("Help:", e.help())

print("#"*40, end="\n\n")
#################################