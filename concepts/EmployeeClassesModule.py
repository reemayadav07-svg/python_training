"""
Keeping all classes which we are planning to use in other programs
This file is called module OR python-library
"""

# ---------------
# EmployeeClass1
# ---------------

class EmployeeClass1:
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

#################################



# ---------------
# EmployeeClass2
# ---------------
class EmployeeClass2:
    # 1. we need method to store name, email, phone inside each cubicle/instance-object
    def store_name_email_phone(self, name, email, phone=None):
        self.name = name
        self.email = email
        self.phone = phone

    # 2. we need method to get name, email, phone which is present inside each cubicle/instance-object
    def get_name_email_phone(self):
        my_dictionary = {'name': self.name, 'email': self.email, 'phone': self.phone}
        return my_dictionary

#################################

# ---------------
# EmployeeClass3
# ---------------
class EmployeeClass3:

    @staticmethod
    def write_to_json(data, json_file_path):

        my_json_file_handle = open(file=json_file_path, mode="w")

        import json
        json.dump(data, my_json_file_handle)

        my_json_file_handle.close()

#################################