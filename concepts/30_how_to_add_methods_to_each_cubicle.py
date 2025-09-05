"""
How to add methods to each cubicle/object?
- Define all methods in class, it will automatically add all methods to each and every cubicle/object
"""

"""
Requirement:
1. we need method to store company_name and slack channel inside cubicle or class-object
2. we need method to get company_name and slack channel which is present inside cubicle or class-object
3. we need method to store name, email, phone inside each cubicle/instance-object
4. we need method to get name, email, phone which is present inside each cubicle/instance-object
5. we need method which takes company details stored inside cubicle or class-object, and 
    write to json file
6. we need method which takes company details (manually-we-will-pass), and write to json file
"""

"""
We need to decide, which cubicle/object access we need inside each method


**Inside method, We need access to class object
1. we need method to store company_name and slack channel inside cubicle or class-object
2. we need method to get company_name and slack channel which is present inside cubicle or class-object
5. we need method which takes company details stored inside cubicle or class-object, and 
    write to json file
    
**Inside method, We need access to instance object
3. we need method to store name, email, phone inside each cubicle/instance-object
4. we need method to get name, email, phone which is present inside each cubicle/instance-object

**Inside method, We DON'T want any object(neither class-object or instance-object)
6. we need method which takes company details (manually-we-will-pass), and write to json file
"""

"""
We will implement in next programs
"""