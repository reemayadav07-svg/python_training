"""
Program on regular expression:

Get data from sample_data.txt file

then

extract
IP
DATE
URL
using regular expression
"""
import re
from time import process_time

print("Get data from sample_data.txt file")
print("-"*20)
# ---------------

my_sample_data_file_handle = open(file=r"C:\Users\06204H744\Desktop\DSW_DIA\python_training\programs\sample_data.txt", mode="r")
file_contents = my_sample_data_file_handle.readlines()
my_sample_data_file_handle.close()

print(file_contents)

print("#"*40, end="\n\n")
#################################


print("Check whether lines are starting with IP address")
print("-"*20)
# ---------------


for line in file_contents:
    match_result = re.match("123.123.123.123", line)
    print("Each Line:", line)
    print("match: result", match_result)


print("#"*40, end="\n\n")
#################################
print("Check whether lines are starting with IP address")
print("Writing pattern for IP address")
print("-"*20)
# ---------------

for line in file_contents:
    # match_result = re.match("\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d", line)
    # OR # we can mix actual data and pattern
    # match_result = re.match("\d23\.\d2\d\.\d\d\d\.\d\d\d", line)
    # OR
    match_result = re.match("\d{3}\.\d{3}\.\d{3}\.\d{3}", line)

    print("Each Line:", line)
    print("match: result", match_result)

# COMMENT-1
"""
Regular Expression:

IDENTIFIERS
\d -> any ONE digit between 0 to 9
\D -> any ONE non-digit character. means, any character except digits
\s -> on Space
\S -> any character except space,
. -> any ONE any character. TO tell some character
\. -> to strictly to tell DOT only
\w -> [0-9A-Za-z_] # any one character in this group 
\W -> [^0-9A-Za-z_] # Excluding these characters, any one character

Quantifiers
\d{3} -> put \d 3 times
\d{1,3} -> it can be 1 digit OR
            it can be 2 digits OR
            it can be 3 digit 

"""

print("#"*40, end="\n\n")
#################################
# ---------------
# Modifiers
# ---------------
# * -> to make 0 or more times
# + -> to make 1 or more times
# ? -> to make 0 or 1 time
#################################

"""
Example-1

pattern = r[ea]d

Meaning: r followed by any one character in this group, either e or a

input data:
rd # This will NOT match
red  # This will match
rad   # This will match
read   # This will NOT match
reeeaaad  # This will NOT match
raaaeeed  # This will NOT match
reaeaead  # This will NOT match
"""


"""
Example-2

pattern = r[ea]+d

Meaning: r followed by any one character in this group, either e or a, minimum 1 or more times

input data:
rd # This will NOT match
red  # This will match
rad   # This will match
read   # This will match
raed # This will match
reeeaaad  # This will match
raaaeeed  # This will match
reaeaead  # This will match
"""

"""
Example-3

pattern = r[ea]*d

Meaning: r followed by any one character in this group, either e or a, minimum 0 or more times

input data:
rd # This will match
red  # This will match
rad   # This will match
read   # This will match
raed # This will match
reeeaaad  # This will match
raaaeeed  # This will match
reaeaead  # This will match
"""

"""
Example-4

pattern = r[ea]?d

Meaning: r followed by any one character in this group, either e or a, minimum 0 or maximum 1

input data:
rd # This will match
red  # This will match
rad   # This will match
read   # This will NOT match
raed # This will NOT match
reeeaaad  # This will NOT match
raaaeeed  # This will NOT match
reaeaead  # This will NOT match
"""


"""
Example-5

pattern = r[ea]{2}d

Meaning: r followed by any one character in this group, either e or a, exactly 2 numbers

input data:
rd # This will NOT match
red  # This will NOT match
rad   # This will NOT match
read   # This will match
raed # This will match
raad # This will match
reed # This will match
reeeaaad  # This will NOT match
raaaeeed  # This will NOT match
reaeaead  # This will NOT match
"""

"""
Example-6

pattern = r(ea)d # this is equal to 'read'

Meaning: r followed by exact word 'ea' followed by d

input data:
rd # This will NOT match
red  # This will NOT match
rad   # This will NOT match
read   # This will match
raed # This will NOT match
raad # This will NOT match
reed # This will NOT match
reeeaaad  # This will NOT match
raaaeeed  # This will NOT match
reaeaead  # This will NOT match
"""

"""
Example-7

pattern = r(ea)*d 

Meaning: r followed by exact word 'ea'  0 or more times then followed by d

input data:
rd # This will match
red  # This will NOT match
rad   # This will NOT match
read   # This will match
raed # This will NOT match
raad # This will NOT match
reed # This will NOT match
reeeaaad  # This will NOT match
raaaeeed  # This will NOT match
reaeaead  # This will match
"""

"""
Example-8

pattern = rea*d # this is equal to 'read'

Meaning: 're' followed by exact 'a'  0 or more times then followed by d

input data:
rd # This will NOT match
red  # This will match
rad   # This will NOT match
read   # This will match
raed # This will NOT match
raad # This will NOT match
reed # This will NOT match
reeeaaad  # This will NOT match
raaaeeed  # This will NOT match
reaeaead  # This will NOT match
reaaaaaaaaaad # This will match
"""
print("Extract IP")
print("-"*20)
# ---------------

for line in file_contents:
    match_result = re.match("(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", line)
    if match_result is not None:
        ip = match_result.group(1)
        print(ip)


# COMMENT
"""
put () to IP address pattern to capture IP address
This is called grouping
each group will be having indexes starting from 1
"""

print("#"*40, end="\n\n")
#################################
print("Extract IP, DATE")
print("-"*20)
# ---------------

for line in file_contents:
    match_result = re.match("(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[A-Za-z]{3}/\d{4})", line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        print(ip, dt)

# COMMENT
"""
26/Apr/2000

26
----
\d\d # exactly 2 numbers
\d{2} # exactly 2 numbers
[0-9][0-9] # exactly 2 numbers
[0-9]{2} # exactly 2 numbers
\d[0-9] # exactly 2 numbers
[0-9]\d # exactly 2 numbers

\d{1,2} # minimum 1, maximum 2
[0-9]{1,2} # minimum 1, maximum 2
\d?\d # minimum 1, maximum 2
[0-9]?[0-9] # minimum 1, maximum 2
[0-9]?\d # minimum 1, maximum 2
\d?[0-9] # minimum 1, maximum 2
----

Apr
----
[A-Z][a-z][a-z]
# OR
[A-Z][a-z]{2}
# OR
[a-zA-Z]{3}
# OR
(Jan|Feb|Mar|Apr)
----
"""

print("#"*40, end="\n\n")
#################################
print("Extract IP, DATE, URL")
print("-"*20)
# ---------------

for line in file_contents:
    match_result = re.match("(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[A-Za-z]{3}/\d{4}).*(http[s]?://[a-zA-Z./_0-9?]+)", line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        print(ip, dt, url)

# COMMENT
"""
http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF


http[s]?://[a-zA-Z./_0-9?]+

# inside [], no special meaning. so ? is represent question mark only


http[s]? -> s is optional, i.e 0 or 1 time
https? -> s is optional, i.e 0 or 1 time
(https)? -> exact word 'https' is optional, i.e 0 or 1 time

[https]? -> Any one character in this group, it can be 'h' or 't' or 'p' or 's' 
                0 or 1 time

[htps]? -> Any one character in this group, it can be 'h' or 't' or 'p' or 's' 
                0 or 1 time

[htttttttttttttttps]? -> Any one character in this group, it can be 'h' or 't' or 'p' or 's' 
                0 or 1 time

# if we put more than one 't', it is same as putting 't' one time only

"""

print("#"*40, end="\n\n")
#################################