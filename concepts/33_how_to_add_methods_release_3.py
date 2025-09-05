"""
How to add methods,

Here we will implement,

**Inside method, We DON'T want any object(neither class-object or instance-object)
6. we need method which takes company details (manually-we-will-pass), and write to json file
"""
print("Writing Class")
print("-"*20)
# ---------------

class Employee:
    
    @staticmethod
    def write_to_json(data, json_file_path):
        
        my_json_file_handle = open(file=json_file_path, mode="w")

        import json
        json.dump(data, my_json_file_handle)

        my_json_file_handle.close()


print("#"*40, end="\n\n")
#################################

print("Write to json file")
print("-"*20)
# ---------------

data = {"company": "XYZ Company", "location": "XYZ Location"}
Employee.write_to_json(data, "company_details_2.json")

print("Created company_details_2.json file, Please check")

print("#"*40, end="\n\n")
#################################
print("Take input from user and Write to json file")
print("-"*20)
# ---------------

company_name = input("Enter company name: ")
location = input("Enter location: ")

data = {"company": company_name, "location": location}
Employee.write_to_json(data, "company_details_3.json")

print("Created company_details_3.json file, Please check")

print("#"*40, end="\n\n")
#################################