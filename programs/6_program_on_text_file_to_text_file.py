"""
Get data from sample_data.txt file

then

extract
IP
DATE
URL

then

write extracted information to log_report_3.txt

Expected Content In log_report_3.txt
-----------------
    IP                      DATE                    URL
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
-----------------

"""

print("Get data from sample_data.txt file")
print("-"*20)
# ---------------

my_sample_data_file_handle = open(file=r"C:\Users\06204H744\Desktop\DSW_DIA\python_training\programs\sample_data.txt", mode="r")
file_contents = my_sample_data_file_handle.readlines()
my_sample_data_file_handle.close()

print(file_contents)

print("#"*40, end="\n\n")
#################################

print("Extract Information and print")
print("-"*20)
# ---------------

for each_line in file_contents:
    if each_line.startswith("123"):
        # print("Each Line:", each_line)
        sp = each_line.split()
        # print("Splited Value:", sp, end="\n\n")
        ip =sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:51'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        # 1-way to remove "
        url_1 = raw_url.strip('"') # both ends
        # 2-way to remove "
        url = raw_url.removeprefix('"').removesuffix('"')

        print(ip, dt, url)

print("#"*40, end="\n\n")
#################################

print("Extract Information and write to log_report_3.txt")
print("-"*20)
# ---------------

my_out_file_handle = open(file="log_report_3.txt", mode="w")

print("IP", "DATE", "URL", sep="\t", file=my_out_file_handle)

for each_line in file_contents:
    if each_line.startswith("123"):
        # print("Each Line:", each_line)
        sp = each_line.split()
        # print("Splited Value:", sp, end="\n\n")
        ip =sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:51'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        # 1-way to remove "
        url_1 = raw_url.strip('"') # both ends
        # 2-way to remove "
        url = raw_url.removeprefix('"').removesuffix('"')

        print(ip, dt, url, sep="\t", file=my_out_file_handle)


my_out_file_handle.close()

print("Created log_report_3.txt, Please check")

print("#"*40, end="\n\n")
#################################
# ---------------
# Library: For directory and files
# ---------------
# library name: os
# Library documentation: https://docs.python.org/3/library/os.html
#################################

# ---------------
# Library: for json file
# ---------------
# library name: json
# Library documentation: https://docs.python.org/3/library/json.html
#################################