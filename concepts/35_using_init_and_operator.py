"""
In this program,
1. Changing functionality of __init__ which coming from object class
"""

print("OVERRIDING __init__ methods coming from object class")
print("-"*20)
# ---------------

# When we create object
# like
# e1 = Employee
# then
# internally, it will execute 2 methods which is coming from object class
# 1. __new__() -> This is called CONSTRUCTOR
# 2. __init__() -> This is called INITIALIZER
# both will execute when we create object like e1=Employee()


class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last
    
    def get_full_name(self):
        return self.first + " " + self.last

e1 = Employee("fname", "lname") # Internally, it will goto init.
print(e1.get_full_name())

print("#"*40, end="\n\n")
#################################