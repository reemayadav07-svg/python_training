"""
Frozenset:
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
# Frozenset Shortcut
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

print("Frozenset PART-1")
print("How to store values")
print("-"*20)
# ---------------

# We dont have shortcut for frozenset
my_fs = frozenset({10, 10, 10, 20, 20, 20, "Python", "Python"})
print(my_fs)

print("#"*40, end="\n\n")
#################################

print("Frozenset PART-2")
print("List of methods present in 'frozenset' class")
print("-"*20)
# ---------------

print(dir(frozenset))

print("#"*40, end="\n\n")
#################################

print("Frozenset PART-3")
print("union, intersection, difference methods")
print("-"*20)
# ---------------

python_course_candidates = frozenset({"emp-1", "emp-2", "emp-3", "emp-4"})
print("python courses candidates:", python_course_candidates)

java_course_candidates = frozenset({"emp-3", "emp-4", "emp-5", "emp-6"})
print("java courses candidates:", java_course_candidates)


all_employees = python_course_candidates.union(java_course_candidates)
print("all employes:", all_employees)

employees_enrolled_for_both_courses = python_course_candidates.intersection(java_course_candidates)
print("employees_enrolled_for_both_courses:", employees_enrolled_for_both_courses)

employee_enrolled_only_python =python_course_candidates.difference(java_course_candidates)
print("employee_enrolled_only_python:", employee_enrolled_only_python)

print("#"*40, end="\n\n")
#################################