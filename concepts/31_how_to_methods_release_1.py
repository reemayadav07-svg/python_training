"""
Here we are implementing only class methods
which means, method which need class object access
"""

"""
List of methods

1. we need method to store company_name and slack channel inside cubicle or class-object
2. we need method to get company_name and slack channel which is present inside cubicle or class-object
3. we need method which takes company details stored inside cubicle or class-object, and 
    write to json file
"""

print("Writing class")
print("-"*20)
# ---------------

class Employee:
    # 1. we need method to store company_name and slack channel inside cubicle or class-object
    @classmethod
    def store_company_details(cls, company_name, slack_channels):
        cls.company_name = company_name
        cls.slack_channels = slack_channels

    # 2. we need method to get company_name and slack channel which is present inside cubicle or class-object
    @classmethod
    def get_company_details(cls):
        my_dictionary = {"company_name": cls.company_name, "slack_channels": cls.slack_channels}
        return my_dictionary

    # 3. we need method which takes company details stored inside cubicle or class-object, and
    #     write to json file
    @classmethod
    def write_company_details_to_json(cls, json_file_path):

        company_data = cls.get_company_details()

        my_json_file_handle = open(file=json_file_path, mode="w")
        import json
        json.dump(company_data, my_json_file_handle) # dump is write-function
        my_json_file_handle.close()

print("#"*40, end="\n\n")
#################################


print("Store Values and Get Company Details")
print("-"*20)
# ---------------

Employee.store_company_details("XYZ Company", ["python-concepts", "python-programs"])
# Internally class-object 'Employee' will be passed to 'cls'
# We NO-NEED to pass anything to 'cls'

print("Company Details:", Employee.get_company_details(), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
#################################

print("Write to company_details.json file")
print("-"*20)
# ---------------

Employee.write_company_details_to_json("company_details.json")
print("Created company_details.json file, Please check company_details.json file.")

print("#"*40, end="\n\n")
#################################

# ---------------
# @classmethod
# ---------------
# - @classmethod is function called decorator
# - we can call any methods using either instance-object or class-object,
# - @classmethod will make sure to pass ALWAYS class-object to 'cls' eventhough we are
#   calling with instance-object
#################################