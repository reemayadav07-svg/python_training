"""
From the given string,
extract
IP
DATE
PICS
URL

Expected Output:
---------------------
123.123.123.123
26/Apr/2000
wpaper.gif
http://www.jafsoft.com/asctortf/
---------------------
"""
print("Sample Data:")
print("-"*20)
# ---------------

sample_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
print(sample_data)

print("#"*40, end="\n\n")
#################################

print("type Sample Data:")
print("-"*20)
# ---------------

sample_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
print(type(sample_data))

print("#"*40, end="\n\n")
#################################

print("Extract PICS-1-WAY")
print("-"*20)
# ---------------

sample_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'

start_index = sample_data.find("/pics/")
start_index = start_index + len("/pics/")
# print(sample_data[start_index]) # w

# 1-way
# end_index = sample_data.find("HTTP")
# end_index = end_index-1
# print(sample_data[start_index:end_index])

# 2-way
end_index = sample_data.find(" ", start_index)

img = sample_data[start_index:end_index]
print(img)

# Example
# >>> # About 'find' method
# >>> # Feature-1
# >>> my_string = "WEL COME"
# >>> my_string.find("E") # returns index of 1st occurrence of 'E'
# 1
# >>>
# >>> # Feature-2
# >>> my_string = "WEL COME"
# >>> my_string.find("E", 3) # start from index-3 onwards
# 7
# >>>
# >>> # Feature-3
# >>> my_string = "WEL COME"
# >>> my_string.find("COME") # returns index of 1st character i.e 'C' here
# 4
# >>> # Feature-4
# >>> my_string = "WEL COME"
# >>> my_string.find("XYZ") # returns -1, if not found
# -1
# >>>

print("#"*40, end="\n\n")
#################################

print("Extract PICS-2-WAY")
print("-"*20)
# ---------------

sample_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
sp = sample_data.split(" ")
print("Splitted Values:", sp, end="\n\n")

raw_img = sp[6] # '/pics/wpaper.gif',

# 1-way to remove /pics/
img_1 = raw_img[6:]

# 2-way to remove /pics/
raw_img_sp = raw_img.split("/")
print("raw_img_sp:", raw_img_sp) # ['', 'pics', 'wpaper.gif']
img_2 = raw_img_sp[-1]

# 3-way to remove /pics/
start_index = raw_img.rfind("/") # from right, 1st slash
start_index = start_index + 1
img_3 = raw_img[start_index:]

# 4-way to remove /pics/
img_4 = raw_img.removeprefix("/pics/")

print(img_1, img_2, img_3, img_4, sep="\n")

print("#"*40, end="\n\n")
#################################