"""
After storing the values, check what is present inside each cubicle or object
"""

print("Writing our own class")
print("-"*20)
# ---------------

class Employee(object):
    pass

print("#"*40, end="\n\n")
#################################

print("Create 2 objects/cubicles memory location")
print("-"*20)
# ---------------

e1 = Employee()
e2 = Employee()

print("#"*40, end="\n\n")
#################################

# ---------------
# Total we have 3 objects/cubicles in the memory
# ---------------
# 1. CLASS OBJECT: 'Employee': One cubicle/object is getting created in the name of class
#               - This cubicle to store common data
# 2. INSTANCE OBJECTS: e1 & e2 cubicles/objects which we created
#################################

print("Store COMMON data inside cubicle or class-object 'Employee'")
print("-"*20)
# ---------------

Employee.company_name = "XYZ Company"
# Inside cubicle, it will create one variable called 'company_name' and store the value 'XYZ Company'
Employee.slack_channel_1 = "Python-concepts"
# Inside cubicle, it will create one more variable called 'slack_channel_1' and store the value 'Python-concepts'
Employee.slack_channel_2 = "Python-programs"
# Inside cubicle, it will create one more variable called 'slack_channel_2' and store the value 'Python-programs'

# So, finally inside class-object / cubicle we have 3 variables

print("#"*40, end="\n\n")
#################################

print("Store data inside cubicle or instance-object 'e1'")
print("-"*20)
# ---------------

e1.name = "emp-1"
# Inside cubicle/object e1, it will create one variable 'name' and store the value 'emp-1'
e1.email = "emp-1@somewebsite.com"
# Inside cubicle/object e1, it will create another variable 'email' and store the value "emp-1@somewebsite.com"

# So, finally we have 2 variables inside cubicle-e1

print("#"*40, end="\n\n")
#################################

print("Store data inside cubicle or instance-object 'e2'")
print("-"*20)
# ---------------

e2.name = "emp-2"
# Inside cubicle/object e2, it will create one variable 'name' and store the value 'emp-2'
e2.email = "emp-2@somewebsite.com"
# Inside cubicle/object e2, it will create another variable 'email' and store the value "emp-2@somewebsite.com"
e2.phone = 123456
# Inside cubicle/object e2, it will create another variable 'phone' and store the value 123456

# So, finally we have 3 variables inside e2 cubicle

print("#"*40, end="\n\n")
#################################

print("1-WAY: WHAT is present inside cubicle or class-object 'Employee':")
print("-"*20)
# ---------------

print(dir(Employee))

print("#"*40, end="\n\n")
#################################

print("2-WAY: WHAT is present inside cubicle or class-object 'Employee':")
print("-"*20)
# ---------------

print(vars(Employee))

print("#"*40, end="\n\n")
#################################



print("1-WAY: WHAT is present inside cubicle or instance-object 'e1':")
print("-"*20)
# ---------------

print(dir(e1))

print("#"*40, end="\n\n")
#################################

print("2-WAY: WHAT is present inside cubicle or class-object 'e1':")
print("-"*20)
# ---------------

print(vars(e1))

print("#"*40, end="\n\n")
#################################


print("1-WAY: WHAT is present inside cubicle or instance-object 'e2':")
print("-"*20)
# ---------------

print(dir(e2))

print("#"*40, end="\n\n")
#################################

print("2-WAY: WHAT is present inside cubicle or class-object 'e2':")
print("-"*20)
# ---------------

print(vars(e2))

print("#"*40, end="\n\n")
#################################

"""
How to retrieve values from vars() function output
"""

print("Writing our own class")
print("-"*20)
# ---------------

class Employee(object):
    pass

print("#"*40, end="\n\n")
#################################

print("Create 1 objects/cubicles memory location")
print("-"*20)
# ---------------

e1 = Employee()

print("#"*40, end="\n\n")
#################################

# ---------------
# Total we have 2 objects/cubicles in the memory
# ---------------
# 1. CLASS OBJECT: 'Employee': One cubicle/object is getting created in the name of class
#               - This cubicle to store common data
# 2. INSTANCE OBJECTS: e1 cubicle/object which we created
#################################

print("Store COMMON data inside cubicle or class-object 'Employee'")
print("-"*20)
# ---------------

Employee.company_name = "XYZ Company"
# Inside cubicle, it will create one variable called 'company_name' and store the value 'XYZ Company'
Employee.slack_channel_1 = "Python-concepts"
# Inside cubicle, it will create one more variable called 'slack_channel_1' and store the value 'Python-concepts'
Employee.slack_channel_2 = "Python-programs"
# Inside cubicle, it will create one more variable called 'slack_channel_2' and store the value 'Python-programs'

# So, finally inside class-object / cubicle we have 3 variables

print("#"*40, end="\n\n")
#################################

print("Store data inside cubicle or instance-object 'e1'")
print("-"*20)
# ---------------

e1.name = "emp-1"
# Inside cubicle/object e1, it will create one variable 'name' and store the value 'emp-1'
e1.email = "emp-1@somewebsite.com"
# Inside cubicle/object e1, it will create another variable 'email' and store the value "emp-1@somewebsite.com"

# So, finally we have 2 variables inside cubicle-e1

print("#"*40, end="\n\n")
#################################

print("Example-1: Access individual values from e1, vars() output:")
print("-"*20)
# ---------------

vars_output = vars(e1)

print("vars_output:", vars_output, end="\n\n")

print("type of vars_output:", type(vars_output), end="\n\n")

print("Name:", vars_output["name"])
print("Email:", vars_output["email"])

print("#"*40, end="\n\n")
#################################

print("Example-2: Access individual values from Employee-object, vars() output:")
print("-"*20)
# ---------------

vars_output = vars(Employee)

print("vars_output:", vars_output, end="\n\n")

print("type of vars_output:", type(vars_output), end="\n\n")

print("list all methods present in some class called mappingproxy :", dir(vars_output), end="\n\n")

print("'__module__':", vars_output.get("__module__"), end="\n\n")

print("__firstlineno__:", vars_output.get("__firstlineno__"), end="\n\n")

print("All keys:", vars_output.keys(), sep="\n", end="\n\n")

print("All Values:", vars_output.values(), sep="\n", end="\n\n")

print("All Items:", vars_output.items(), sep="\n", end="\n\n")

#
# print("Name:", vars_output["name"])
# print("Email:", vars_output["email"])

print("#"*40, end="\n\n")
#################################