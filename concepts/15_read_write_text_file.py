"""
Reading and writing to text file with any extension like .log, .txt, .yourlog etc
"""

"""
We need to follow 3 steps
1. connect to file
2. read and write
3. disconnect
"""

"""
We have functions for all 3 steps
1. connect to file
    - open() function
2. read and write
    - FOR WRITING: 1) write() 2) writelines() 3) print-function
    - FOR READING: 1) read() 2) readlines() 3) readline
3. disconnect
"""
print("All write operations")
print("-"*20)
# ---------------

# Step-1. connect to file
my_file_handle = open(file="my_out_file.txt", mode="w")
# mode 'w':
#           - Write Only Mode,
#           - It will create new file,
#           - IMPORTATNT: It will erase existing file content
# mode 'r':
#           - Read Only Mode,
#           - It will NOT create new file,
# mode 'a':
#           - Append Only Mode,
#           - It will create new file, only if file not present
#
# NOTE: if we add + then it enables both read & write mode
#   w+, r+, a+

# Step-2. write

# Data
x = 10
y = "Python"

# 1) write() # We can pass ONE-STRING
my_file_handle.write(str(x)+"\n")
my_file_handle.write(y+"\n")

# 2)writelines # we can pass any collection like list/tuple etc
L = [str(x)+"\n", y+"\n"]
my_file_handle.writelines(L)

# 3) print-function
print(x, y, 20, "Java", sep="\n" ,file=my_file_handle)

# Step-3. disconnect
my_file_handle.close()

print("""
Created my_out_file.txt, Please check
""")

print("#"*40, end="\n\n")
#################################
print("Reading file using 1) read()")
print("-"*20)
# ---------------

# Step-1. connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2. read
file_content = my_file_handle.read()
# return entire file content in ONE-STRING
print("file_content:", file_content, sep="\n", end="\n\n")
print("file_content in raw format:", repr(file_content), sep="\n", end="\n\n")

# Step-3. disconnect
my_file_handle.close()

print("#"*40, end="\n\n")
#################################


print("Reading file using 2) readlines()")
print("-"*20)
# ---------------

# Step-1. connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2. read
file_content = my_file_handle.readlines()
# return entire file content in ONE-LIST
print("file_content:", file_content, sep="\n", end="\n\n")


# Step-3. disconnect
my_file_handle.close()

print("#"*40, end="\n\n")
#################################
print("Reading file using 3) readline()")
print("-"*20)
# ---------------

# Step-1. connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2. read
file_content = my_file_handle.readline()
# It will read oneline
print("1st line:", file_content)

file_content = my_file_handle.readline()
# It will read oneline
print("2nd line:", file_content)

file_content = my_file_handle.readline()
# It will read oneline
print("3rd line:", file_content)

# Step-3. disconnect
my_file_handle.close()

print("#"*40, end="\n\n")
#################################

print("Reading file using 3) read line by line using for-loop")
print("-"*20)
# ---------------

# Step-1. connect to file
my_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2. read
for line in my_file_handle: # It will read one line in each iteration
    print("Each Line", line)

# Step-3. disconnect
my_file_handle.close()

print("#"*40, end="\n\n")
#################################