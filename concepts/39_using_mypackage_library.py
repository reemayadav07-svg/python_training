"""
PACKAGES: If we are developing more modules then we can keep/organize
in folders & subfolders. these folders & subfolders are called PACKAGES
"""

print("1-way: using 'import-statement':'")
print("-"*20)
# ---------------

import myprojectlib.db.mymodule

print("Course Name:", myprojectlib.db.mymodule.course)

add_result = myprojectlib.db.mymodule.add(1, 2)
print("add_result:", add_result)

e1 = myprojectlib.db.mymodule.Employee("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
#################################

print("2-way: using 'from-import-statement':'")
print("-"*20)
# ---------------

from myprojectlib.db.mymodule import course, add, Employee

print("Course Name:", course)

add_result = add(1, 2)
print("add_result:", add_result)

e1 = Employee("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
#################################

print("WITH SHORT NAME: 1-way: using 'import-statement':'")
print("-"*20)
# ---------------

import myprojectlib.db.mymodule as mm

print("Course Name:", mm.course)

add_result = mm.add(1, 2)
print("add_result:", add_result)

e1 = mm.Employee("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
#################################

print("WITH SHORT NAME: 2-way: using 'from-import-statement':'")
print("-"*20)
# ---------------

from myprojectlib.db.mymodule import course as c, add as a, Employee as E

print("Course Name:", c)

add_result = a(1, 2)
print("add_result:", add_result)

e1 = E("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
#################################