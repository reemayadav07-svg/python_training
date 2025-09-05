"""
2 things
1. List of directories where import will search for module or package
2. How to add new location to import search path
"""

print("1. List of directories where import will search for module or package")
print("-"*20)
# ---------------
import mymodule

import sys
print(sys.path)

print("#"*40, end="\n\n")
#################################

print("2. How to add new location to import search path")
print("-"*20)
# ---------------

import sys
sys.path.append(r"D:\mylib1")
sys.path.append(r"D:\mylib2")
sys.path.append(r"D:\some_mount_point")
print(sys.path)

print("#"*40, end="\n\n")
#################################