"""
Beautifulsoup library: for webscraping and xml

Documentation: https://pypi.org/project/beautifulsoup4/
"""

print("Get data from website and print")
print("-"*20)
# ---------------

import requests
response = requests.get("https://www.python.org/", verify=False) # Don't verify any certificate in my system
website_content = response.text
print(website_content)

print("#"*40, end="\n\n")
#################################


print("Create object Beautifulsoup class with website_content")
print("-"*20)
# ---------------

from bs4 import BeautifulSoup
soup = BeautifulSoup(website_content, "html.parser")
print(soup)

print("#"*40, end="\n\n")
#################################

print("Neat display")
print("-"*20)
# ---------------

print(soup.prettify())

print("#"*40, end="\n\n")
#################################
print("Only Head Tag Content")
print("-"*20)
# ---------------

print(soup.head)

print("#"*40, end="\n\n")
#################################


print("Only Body Tag Content")
print("-"*20)
# ---------------

print(soup.body)

print("#"*40, end="\n\n")
#################################
print("1st script tag: check in entire website content")
print("-"*20)
# ---------------

script_tag = soup.script
print(script_tag)

print("#"*40, end="\n\n")
#################################

print("1st script tag: check within head tag")
print("-"*20)
# ---------------

script_tag = soup.head.script
print(script_tag)
# <script data-domain="python.org" defer="" src="https://analytics.python.org/js/script.outbound-links.js"></script>

print("#"*40, end="\n\n")
#################################

print("1st script tag: Attributes")
print("-"*20)
# ---------------

script_tag = soup.head.script
# print(script_tag)
# <script data-domain="python.org" defer="" src="https://analytics.python.org/js/script.outbound-links.js"></script>
print(type(script_tag))
data_domain = script_tag.get("data-domain")
defer = script_tag.get("defer")
src = script_tag.get("src")

script_tag_dictionary = {"data-domain": data_domain, "defer": defer, "src": src}
print(script_tag_dictionary)

print("#"*40, end="\n\n")
#################################
print("TItle Tag")
print("-"*20)
# ---------------

title_tag = soup.title.text
print(title_tag)

print("#"*40, end="\n\n")
#################################


print("Main Menu Tag <nav></nav>")
print("-"*20)
# ---------------

main_nav_tag = soup.find(id="mainnav")
print(main_nav_tag)

print("#"*40, end="\n\n")
#################################

print("find all <li>")
print("-"*20)
# ---------------

all_li_tags = main_nav_tag.ul.find_all("li")
print(all_li_tags)

print("#"*40, end="\n\n")
#################################

print("first <li> tag")
print("-"*20)
# ---------------

first_li_tag = all_li_tags[0]
print(first_li_tag)

print("#"*40, end="\n\n")
#################################

print("first <li> tag content")
print("-"*20)
# ---------------

first_menu = first_li_tag.a.text
print(first_menu)

print("#"*40, end="\n\n")
#################################
print("first <li> tag content")
print("-"*20)
# ---------------

first_menu = first_li_tag.a.text
print(first_menu)

print("#"*40, end="\n\n")
#################################

print("All Menu Items")
print("-"*20)
# ---------------

main_menu = []
for each_li_tag in all_li_tags:
    each_name = each_li_tag.a.text
    main_menu.append(each_name)

print(main_menu)

print("#"*40, end="\n\n")
#################################
print("All paragraphs tags")
print("-"*20)
# ---------------

all_paragraph_tags = soup.find_all("p")
print(all_paragraph_tags)

print("#"*40, end="\n\n")
#################################


print("List/tuple/dictionary/set comprehension: One liner")
print("-"*20)
# ---------------

L = [1, 2, 3, 4, 5, 6, 7]
print("L:", L)

square_L = [i*i  for i in L]
print("square_L:", square_L)

square_even_nos = [i*i   for i in L   if i%2 == 0]
print("square_even_nos:", square_even_nos)

print("#"*40, end="\n\n")
#################################

print("All paragraphs content")
print("-"*20)
# ---------------

all_paragraph_content = [each_p_tag.text        for each_p_tag in all_paragraph_tags]
print("all_paragraph_content:", all_paragraph_content)

print("#"*40, end="\n\n")
#################################
print("main_menu Items")
print("-"*20)
# ---------------

new_main_menu = []
for each_li_tag in all_li_tags:
    if each_li_tag.get("id") is not None:
        each_name = each_li_tag.a.text
        new_main_menu.append(each_name)

print(new_main_menu)

print("#"*40, end="\n\n")
#################################
print("All anchor tags")
print("-"*20)
# ---------------

all_anchor_tags = soup.find_all("a")
print(all_anchor_tags)

print("#"*40, end="\n\n")
#################################

print("All urls")
print("-"*20)
# ---------------

all_urls = [each_a_tag.get("href")      for each_a_tag in all_anchor_tags]
print(all_urls)

print("#"*40, end="\n\n")
#################################

print("Cleaned URL")
print("-"*20)
# ---------------

cleaned_url = [each_url   for each_url in all_urls  if each_url.startswith("http")]
print(cleaned_url)

print("#"*40, end="\n\n")
#################################
print("Create Dictionary")
print("-"*20)
# ---------------


# ---------------
# Make dictionary
# ---------------
# script_tag_dictionary
# title_tag
# main_menu
# all_paragraph_content
# new_main_menu
# cleaned_url
#################################


my_dictionary = {
"script_tag_dictionary": script_tag_dictionary,
"title_tag": title_tag,
"main_menu": main_menu,
"all_paragraph_content": all_paragraph_content,
"new_main_menu": new_main_menu,
"cleaned_url": cleaned_url
}
print(my_dictionary)

print("#"*40, end="\n\n")
#################################

print("Write to web_scraping_report.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="web_scraping_report.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle)

my_json_file_handle.close()

print("Created web_scraping_report.json file, Please check")

print("#"*40, end="\n\n")
#################################