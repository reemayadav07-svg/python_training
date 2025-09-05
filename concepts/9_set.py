"""
set:
        -- We have option to store multiple values like list of employee names
        -- We can store UNIQUE values
        -- NO Index number will be assigned to each values
        -- store in random order
"""
# ---------------
# int, float Shortcut
# ---------------
# 1. int, float
#   a = 10, b = 12.5
#   OR
#   using class name int(10), float(12.5)
#################################

# ---------------
# string Shortcut
# ---------------
# s = ', OR " OR """ OR '''
#
# OR
#
# Using class str("Hello")
#################################

# ---------------
# Tuple Shortcut
# ---------------
# t = (10, 20)
#
# OR
#
# Using class tuple((10, 20))
#################################

# ---------------
# frozenset Shortcut
# ---------------
# NO shortcut to frozenset
#
# OR
#
# Using class frozenset((10, 20))
#################################

# ---------------
# list Shortcut
# ---------------
# L = [10,20]
#
# OR
#
# Using class list([10, 20])
#################################

# ---------------
# Dictionary Shortcut
# ---------------
# d = {"A": 10, "B":20}
#
# OR
#
# Using class dict({"A": 10, "B":20})
#################################


# ---------------
# Set Shortcut
# ---------------
# d = {10, 10, 20, 20}
#
# OR
#
# Using class set({10, 10, 20, 20})
#################################

print("set PART-1")
print("How to store values")
print("-"*20)
# ---------------

my_set = {10, 10, 10, 20, 20, 20, "Python", "Python"}
print(my_set)
# OR
my_set = set({10, 10, 10, 20, 20, 20, "Python", "Python"})
print(my_set)

print("#"*40, end="\n\n")
#################################

print("set PART-2")
print("List of methods present in 'set' class")
print("-"*20)
# ---------------

print(dir(set))

print("#"*40, end="\n\n")
#################################

print("set PART-3")
print("union, intersection, difference methods")
print("-"*20)
# ---------------

python_course_candidates = set({"emp-1", "emp-2", "emp-3", "emp-4"})
print("python courses candidates:", python_course_candidates)

java_course_candidates = set({"emp-3", "emp-4", "emp-5", "emp-6"})
print("java courses candidates:", java_course_candidates)


all_employees = python_course_candidates.union(java_course_candidates)
print("all employes:", all_employees)

employees_enrolled_for_both_courses = python_course_candidates.intersection(java_course_candidates)
print("employees_enrolled_for_both_courses:", employees_enrolled_for_both_courses)

employee_enrolled_only_python =python_course_candidates.difference(java_course_candidates)
print("employee_enrolled_only_python:", employee_enrolled_only_python)

print("#"*40, end="\n\n")
#################################

print("set PART-4")
print("Add/Remove/update")
print("-"*20)
# ---------------

my_set = {"Python", "Java", "Perl"}
print("my_set:", my_set, end="\n\n")


# ADD
my_set.add("C++")
print("my_set after adding C++:", my_set, end="\n\n")

# Remove
my_set.remove("Python")
print("my_set after removing Python:", my_set, end="\n\n")

# Update
another_set = set({"Python-2", "Java-2", "Perl-2"})
print("another_set:", another_set, end="\n\n")

my_set.update(another_set)
print("my_set after updating another_set:", my_set, end="\n\n")


print("#"*40, end="\n\n")
#################################