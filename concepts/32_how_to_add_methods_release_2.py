"""
How to add methods?

Here, we will implement:

**Inside method, We need access to instance object
1. we need method to store name, email, phone inside each cubicle/instance-object
2. we need method to get name, email, phone which is present inside each cubicle/instance-object

"""
print("Writing Class")
print("-"*20)
# ---------------

class Employee:
    # 1. we need method to store name, email, phone inside each cubicle/instance-object
    def store_name_email_phone(self, name, email, phone=None):
        self.name = name
        self.email = email
        self.phone = phone

    # 2. we need method to get name, email, phone which is present inside each cubicle/instance-object
    def get_name_email_phone(self):
        my_dictionary = {'name': self.name, 'email': self.email, 'phone': self.phone}
        return my_dictionary

print("#"*40, end="\n\n")
#################################

print("Create 2 instance objects")
print("-"*20)
# ---------------

e1 = Employee()
e2 = Employee()

print("#"*40, end="\n\n")
#################################

print("Store the values")
print("-"*20)
# ---------------

e1.store_name_email_phone("emp-1", "emp-1@somewebsite.com")
# Internally object 'e1' will be passed to self
e2.store_name_email_phone("emp-2", "emp-2@somewebsite.com", 12345)
# Internally object 'e2' will be passed to self

print("#"*40, end="\n\n")
#################################

print("Get the values")
print("-"*20)
# ---------------

print("Employee 1 details:", e1.get_name_email_phone())
# Internally object 'e1' will be passed to self

print("Employee 2 details:", e2.get_name_email_phone())
# Internally object 'e2' will be passed to self

print("#"*40, end="\n\n")
#################################
print("We Can Get the values using CLASS OBJECT")
print("-"*20)
# ---------------

print("Employee 1 details:", Employee.get_name_email_phone(e1))
# Internally object 'e1' will be passed to self

print("Employee 2 details:", Employee.get_name_email_phone(e2))
# Internally object 'e2' will be passed to self

print("#"*40, end="\n\n")
#################################