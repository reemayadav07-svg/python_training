"""
In this program,
we are supporting + operator

In python, for every operator, there is fixed-name/system-defined name
Example : for +, name is __add__

If we want to support + then we need to write __add__ method in our class
then + will work
"""

print("Supporting + operator")
print("-"*20)
# ---------------

class Employee:
    def __init__(self, name):
        self.name = name
    def get_name(self):
        return self.name

    def __add__(self, second_object): # self=e1, second_object=e2
        concat_result = self.name + second_object.name
        return concat_result

e1 = Employee("emp-1")
e2 = Employee("emp-2")

add_result = e1 + e2 # e1.__add__(e2)
print("add_result =", add_result)


print("#"*40, end="\n\n")
#################################
print("Extend string class")
print("-"*20)
# ---------------

class Employee(str):
    pass

e1 = Employee("emp-1") # it will call str class __init__ because we dont have __init__
e2 = Employee("emp-2")

add_result = e1 + e2 # This will call __add__ present in string class because we dont have __add__ in our class
print("add_result =", add_result)

print("Employee Name:", e1)

print("#"*40, end="\n\n")
#################################
str