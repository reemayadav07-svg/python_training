"""
requests library: for getting website content and API related tasks like testing API etc

Documentation: https://pypi.org/project/requests/
"""
print("Get data from website and print")
print("-"*20)
# ---------------

import requests
response = requests.get("https://www.python.org/")
website_content = response.text
print(website_content)

print("#"*40, end="\n\n")
#################################