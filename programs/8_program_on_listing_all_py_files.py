"""
List all .py files with complete path
"""

r"""
Example:
if we provide C:\python_training folder
then expected output is

C:\python_training\concepts\p1.py
C:\python_training\concepts\p2.py
.
.
C:\python_training\programs\p1.py
C:\python_training\programs\p2.py
.
.
"""

print("List of directories")
print("-"*20)
# ---------------

import os

my_directory = r"C:\python_training"

list_of_directories_and_files = os.walk(my_directory)
list_of_directories_and_files = list(list_of_directories_and_files)
print(list_of_directories_and_files)

print("#"*40, end="\n\n")
#################################

print("List of directories")
print("-"*20)
# ---------------

import os

my_directory = r"C:\python_training"

list_of_directories_and_files = os.walk(my_directory)
list_of_directories_and_files = list(list_of_directories_and_files)
print(list_of_directories_and_files)

print("#"*40, end="\n\n")
#################################

print("List of directories: In dictionary format")
print("-"*20)
# ---------------

import os

my_directory = r"C:\python_training"

list_of_directories_and_files = os.walk(my_directory)
list_of_directories_and_files = dict(enumerate(list_of_directories_and_files))
print(list_of_directories_and_files)

print("#"*40, end="\n\n")
#################################

print("list all directories and files")
print("-"*20)
# ---------------

import os

my_directory = r"C:\python_training"

for each_value in os.walk(my_directory):
    print("Each Value:", each_value)

print("#"*40, end="\n\n")
#################################

print("List all files in folders and subfolders")
print("-"*20)
# ---------------

import os

my_directory = r"C:\python_training"

for each_value_tuple in os.walk(my_directory):
    # each_value = (parent_dir, sub_dirs_list, files_list)
    # print("Each Value:", each_value)
    parent_directory = each_value_tuple[0]
    files_list = each_value_tuple[2]
    for each_file in files_list:
        # each_file_path = os.path.join(parent_directory, each_file)
        each_file_path = parent_directory + "\\" + each_file
        print("File Path:", each_file_path)
    else:
        # after completing for-loop, we need one empty line
        print("\n")

print("#"*40, end="\n\n")
#################################


print("print only .py files")
print("-"*20)
# ---------------

import os

my_directory = r"C:\python_training"

for each_value_tuple in os.walk(my_directory):
    # each_value = (parent_dir, sub_dirs_list, files_list)
    # print("Each Value:", each_value)
    parent_directory = each_value_tuple[0]
    files_list = each_value_tuple[2]
    for each_file in files_list:
        # each_file_path = os.path.join(parent_directory, each_file)
        if each_file.endswith(".py"):
            each_file_path = parent_directory + "\\" + each_file
            print("File Path:", each_file_path)
    else:
        # after completing for-loop, we need one empty line
        print("\n")

print("#"*40, end="\n\n")
#################################


print("print only .txt files")
print("-"*20)
# ---------------

import os

my_directory = r"C:\python_training"

for each_value_tuple in os.walk(my_directory):
    # each_value = (parent_dir, sub_dirs_list, files_list)
    # print("Each Value:", each_value)
    parent_directory = each_value_tuple[0]
    files_list = each_value_tuple[2]
    for each_file in files_list:
        # each_file_path = os.path.join(parent_directory, each_file)
        if each_file.endswith(".txt"):
            each_file_path = parent_directory + "\\" + each_file
            print("File Path:", each_file_path)

print("#"*40, end="\n\n")
#################################