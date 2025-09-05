"""
From the given data,

extract
IP
DATE
URL

Expected Output:
-----------------
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000     http://www.jafsoft.com/asctortf/
-----------------
"""

print("Sample Data:")
print("-"*20)
# ---------------

sample_data ="""
First lets look at a fragment of log file....

fcrawler.looksmart.com - - [26/Apr/2000:00:00:12 -0400] "GET /contacts.html HTTP/1.0" 200 4595 "-" "FAST-WebCrawler/2.1-pre2 (ashen@looksmart.net)"
fcrawler.looksmart.com - - [26/Apr/2000:00:17:19 -0400] "GET /news/news.html HTTP/1.0" 200 16716 "-" "FAST-WebCrawler/2.1-pre2 (ashen@looksmart.net)"

ppp931.on.bellglobal.com - - [26/Apr/2000:00:16:12 -0400] "GET /download/windows/asctab31.zip HTTP/1.0" 200 1540096 "http://www.htmlgoodies.com/downloads/freeware/webdevelopment/15.html" "Mozilla/4.7 [en]C-SYMPA  (Win95; U)"

123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"
123.123.123.123 - - [26/Apr/2000:00:23:47 -0400] "GET /asctortf/ HTTP/1.0" 200 8130 "http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF" "Mozilla/4.05 (Macintosh; I; PPC)"
123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/5star2000.gif HTTP/1.0" 200 4005 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"
123.123.123.123 - - [26/Apr/2000:00:23:50 -0400] "GET /pics/5star.gif HTTP/1.0" 200 1031 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"
123.123.123.123 - - [26/Apr/2000:00:23:51 -0400] "GET /pics/a2hlogo.jpg HTTP/1.0" 200 4282 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"
123.123.123.123 - - [26/Apr/2000:00:23:51 -0400] "GET /cgi-bin/newcount?jafsof3&width=4&font=digital&noshow HTTP/1.0" 200 36 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"

(Note, I've added some space for clarity, and changed the IP number to 123.123.123.123 to protect the privacy of the actual visitor)
"""
print(sample_data)

print("#"*40, end="\n\n")
#################################

print("Type of Sample Data:")
print("-"*20)
# ---------------

print(type(sample_data))

print("#"*40, end="\n\n")
#################################

print("Sample Data In Raw Format:")
print("-"*20)
# ---------------

print(repr(sample_data))

print("#"*40, end="\n\n")
#################################

print("making list of lines")
print("-"*20)
# ---------------

# list_of_lines = sample_data.split("\n")
# OR
list_of_lines = sample_data.splitlines()
print(list_of_lines)

print("#"*40, end="\n\n")
#################################

print("Accessing each value using for-loop")
print("-"*20)
# ---------------

for each_line in list_of_lines:
    print("Each Line:", each_line)

print("#"*40, end="\n\n")
#################################

print("Filter IP address lines")
print("-"*20)
# ---------------

for each_line in list_of_lines:
    if each_line.startswith("123"):
        print("Each Line:", each_line)

print("#"*40, end="\n\n")
#################################

print("Extract Information")
print("-"*20)
# ---------------

for each_line in list_of_lines:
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
# ---------------
# Example on memory allocation
# ---------------
# >>> s = "Hello"
# >>> id(s[0])
# 140723801844528
# >>> id(s[1])
# 140723801845920
# >>> t = "Hello"
# >>> id(t[0])
# 140723801844528
# >>>
# >>> T = ("Hello", 1)
# >>> id(T[0])
# 2698054243872
# >>> T[0]
# 'Hello'
# >>> T[0][0]
# 'H'
# >>> id(T[0][0])
# 140723801844528
# >>> 
# >>> x = "Hello"
# >>> id(x)
# 2698054243872
# >>> 
#################################