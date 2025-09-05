"""
Get data from sample_data.txt file

then

extract
IP
DATE
URL
using regular expression

and write extracted data to database
"""

"""
How to communicate with database in python?

python-program  <-Communicate using library->   any databases

Example:
python-program  <-Communicate using library cx-oracle->   oracle databases
python-program  <-Communicate using library sqlite3->   sqlite databases
"""

"""
We need database..
- We can use SQLite database
- SQLite database is lightweight database
- SQLite database will NOT run any server
- SQLite database will create just one-db file, we can run sql query on that db
"""

"""
How to create and communicate with SQLite database?

2-ways we can create and communicate with SQLite database
    1-way: We can install sqlite database software
    2-way: WITHOUT installing sqlite database software, 
                using python-library sqlite3, we can create and communicate with SQLite database     
"""

print("Create database and table")
print("-"*20)
# ---------------

import sqlite3

print("Create or connect to database, 'mydb.sqlite3'")
my_db_connection = sqlite3.connect("mydb.sqlite3")
print("Done\n")

print("Create cursor")
my_db_cursor = my_db_connection.cursor()
print("Done\n")

print("Create table if not present")
my_query = """
CREATE TABLE IF NOT EXISTS MYTABLE(
IP VARCHAR(100),
DATE VARCHAR(100),
URL VARCHAR(100)
)
"""
my_db_cursor.execute(my_query)
print("Done\n")


print("#"*40, end="\n\n")
#################################
print("Get data from sample_data.txt file")
print("-"*20)
# ---------------

my_sample_data_file_handle = open(file=r"C:\Users\06204H744\Desktop\DSW_DIA\python_training\programs\sample_data.txt", mode="r")
file_contents = my_sample_data_file_handle.readlines()
my_sample_data_file_handle.close()

print(file_contents)

print("#"*40, end="\n\n")
#################################

print("Extract IP, DATE, URL and write extracted data to database")
print("-"*20)
# ---------------
import re
for line in file_contents:
    match_result = re.match("(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[A-Za-z]{3}/\d{4}).*(http[s]?://[a-zA-Z./_0-9?]+)", line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        my_query = f"INSERT INTO MYTABLE VALUES('{ip}', '{dt}', '{url}')"
        print("Execute query:", my_query)
        my_db_cursor.execute(my_query)
        print("One record inserted\n")


my_db_connection.commit()
print("All records are inserted. Please check database\n")

print("#"*40, end="\n\n")
#################################
print("Get data from database")
print("-"*20)
# ---------------

my_query = "SELECT * FROM MYTABLE"
my_db_cursor.execute(my_query)
my_db_result = my_db_cursor.fetchall()
my_db_connection.close()

print(my_db_result)

print("#"*40, end="\n\n")
#################################