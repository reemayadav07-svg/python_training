"""
Inheritance:
1. multilevel inheritance
2. multiple inheritance
"""

"""
Use of inheritance-1
If we already have class and we want add some more methods to it
then instead of modifying existing class we can extend and create subclass
In subclass, add new functionalities and automatically existing class methods also will come internally.
"""

"""
Use of inheritance-2
If some of the methods are common in few classes then
instead of implementing same methods in all the classes,
we can write one common-class, in this common-class, keep common-methods
then inherit this common-class in all other classes
like
how by default all classes are getting from 'object-class' 
"""

"""
Use of inheritance-3
Taking methods from 2 or more classes
"""

print("Making One Class")
print("Inheriting from multiple classes")
print("-"*20)
# ---------------

from EmployeeClassesModule import EmployeeClass1, EmployeeClass2, EmployeeClass3

# multiple inheritance
class Employee(EmployeeClass1, EmployeeClass2, EmployeeClass3):
    pass # Nothing add here

print("#"*40, end="\n\n")
#################################

print("Create instance object")
print("-"*20)
# ---------------

e1 = Employee()

print("#"*40, end="\n\n")
#################################

print("Store company details")
print("-"*20)
# ---------------

Employee.store_company_details("XYZ Company", ["python-concepts", "python-programs"])

print("Company details:", Employee.get_company_details(), sep="\n", end="\n\n")

Employee.write_company_details_to_json("company_details_4.json")

print("""
Created company_details_4.json, Please check
""")

print("#"*40, end="\n\n")
#################################

print("Store employee details")
print("-"*20)
# ---------------

e1.store_name_email_phone("emp-1", "emp-1@somewebsite.com")
print("Employee details:", e1.get_name_email_phone())

print("#"*40, end="\n\n")
#################################

print("Write to json file")
print("-"*20)
# ---------------

data = {"company": "XYZ Company", "Location": "XYZ Location"}
Employee.write_to_json(data, "company_details_5.json")

print("""
Created company_details_5.json file, please check
""")

print("#"*40, end="\n\n")
#################################

print("NO Diamond Problem In Python: Python Use MRO")
print("Solution to Diamond Problem: MRO")
print("-"*20)
# ---------------

class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

# [<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>]

print("#"*40, end="\n\n")
#################################

print("MRO: Method Resolution Order of Employee class")
print("-"*20)
# ---------------

print(Employee.mro())

print("#"*40, end="\n\n")
#################################


print("MRO: Method Resolution Order of 'D' class")
print("-"*20)
# ---------------

print(D.mro())

print("#"*40, end="\n\n")
#################################