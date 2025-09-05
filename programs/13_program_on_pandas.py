"""
Get data from

log_report_3.txt
mydb.sqlite3
web_scraping_report.json

and produce single report

final_report.csv
final_report.xlsx
final_report.json
final_report.xml
"""

print("Get data from log_report_3.txt")
print("-"*20)
# ---------------

import pandas as pd
my_log_report_df = pd.read_csv("log_report_3.txt", sep="\t")
print(my_log_report_df)

print("#"*40, end="\n\n")
#################################

print("Get data from mydb.sqlite3")
print("-"*20)
# ---------------

import sqlite3
my_db_connection = sqlite3.connect("mydb.sqlite3")

import pandas as pd
my_db_data_df = pd.read_sql("SELECT * FROM MYTABLE", my_db_connection)
print(my_db_data_df)

print("#"*40, end="\n\n")
#################################

print("Get data from web_scraping_report.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="web_scraping_report.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle)

my_json_file_handle.close()

print(json_file_content)

print("#"*40, end="\n\n")
#################################

print("Put title tag in list")
print("-"*20)
# ---------------

json_file_content["title_tag"] = [ json_file_content["title_tag"] ]
print(json_file_content)

print("#"*40, end="\n\n")
#################################

print("Put Script tag dictionary in list")
print("-"*20)
# ---------------

json_file_content["script_tag_dictionary"] = list(json_file_content["script_tag_dictionary"].values())
print(json_file_content)

print("#"*40, end="\n\n")
#################################

print("Create DataFrame form json_file_content")
print("-"*20)
# ---------------

web_scraping_report_df = pd.DataFrame(data=json_file_content.values())
print(web_scraping_report_df)

print("#"*40, end="\n\n")
#################################

print("Rotate DataFrame")
print("-"*20)
# ---------------

web_scraping_report_df = web_scraping_report_df.transpose()
print(web_scraping_report_df)

print("#"*40, end="\n\n")
#################################


print("web_scraping_report_df columns")
print("-"*20)
# ---------------

print(web_scraping_report_df.columns)

print("#"*40, end="\n\n")
#################################

print("web_scraping_report_df columns after renaming columns")
print("-"*20)
# ---------------

web_scraping_report_df.columns = json_file_content.keys()
print(web_scraping_report_df.columns)

print("#"*40, end="\n\n")
#################################


print("Empty cells in entire data")
print("-"*20)
# ---------------

print(web_scraping_report_df.isnull())

print("#"*40, end="\n\n")
#################################

print("Total Empty cells in entire data")
print("-"*20)
# ---------------

print(web_scraping_report_df.isnull().sum())

print("#"*40, end="\n\n")
#################################

print("Total Empty cells in title_tag column")
print("-"*20)
# ---------------

print(web_scraping_report_df["title_tag"].isnull().sum())

print("#"*40, end="\n\n")
#################################

print("Fill Empty cells in entire data")
print("-"*20)
# ---------------

web_scraping_report_df = web_scraping_report_df.fillna("Python Training")
print(web_scraping_report_df)

print("#"*40, end="\n\n")
#################################

# ---------------
# For reference: json_file_content dictionary looks like this
# ---------------
# json_file_content = {
#     'script_tag_dictionary': {
#                                 'data-domain': 'python.org',
#                               'defer': '',
#                               'src': 'https://analytics.python.org/js/script.outbound-links.js'
#                               },
#     'title_tag': "some title",
#     'main_menu' : [],
#     'all_paragraph_content' : [],
#     'new_main_menu' : [],
#     'cleaned_url' : []
# }
#################################
print("Merge all 2 files content: Vertically")
print("-"*20)
# ---------------

# We have data in below variables

# Merge Veritically # axis=0
# my_log_report_df
# my_db_data_df

# Merge Horizontally # axis=1
# web_scraping_report_df

import pandas as pd
all_in_one_df = pd.concat([my_log_report_df, my_db_data_df], axis=0)
print(all_in_one_df)

print("#"*40, end="\n\n")
#################################

print("Reindex all_in_one_df")
print("-"*20)
# ---------------

all_in_one_df = all_in_one_df.reset_index(drop=True) # drop existing index column
print(all_in_one_df)

print("#"*40, end="\n\n")
#################################

print("Merge web_scraping_report horizontally")
print("-"*20)
# ---------------

# We have data in below variables

# Merge Veritically # axis=0
# my_log_report_df
# my_db_data_df

# Merge Horizontally # axis=1
# web_scraping_report_df

import pandas as pd
all_in_one_df = pd.concat([all_in_one_df, web_scraping_report_df], axis=1)
print(all_in_one_df)

print("#"*40, end="\n\n")
#################################

print("Fill empty cells")
print("-"*20)
# ---------------

all_in_one_df = all_in_one_df.fillna("Python Training")
print(all_in_one_df)

print("#"*40, end="\n\n")
#################################

print("Write to files and new database table 'mypandastable' ")
print("-"*20)
# ---------------

all_in_one_df.to_csv("final_report.csv", index=False)
all_in_one_df.to_excel("final_report.xlsx", index=False)
all_in_one_df.to_xml("final_report.xml")
all_in_one_df.to_json("final_report.json")
all_in_one_df.to_sql("mypandastable", con=my_db_connection, if_exists="replace")


print("""
Created Below files,
final_report.csv
final_report.xlsx
final_report.json
final_report.xml

Also,

New table, 'mypandastable' created in database, please check

""")


print("#"*40, end="\n\n")
#################################