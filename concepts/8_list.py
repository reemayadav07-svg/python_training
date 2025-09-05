"""
lists:
        -- We have option to store multiple values like list of employee names
        -- We can store DUPLICATE values
        -- Automatically index number will be assigned to each values
"""
print("list PART-1")
print("Store values")
print("-"*20)
# ---------------

# any type of values we can keep
my_list = [10, 12.5, "python", "java", (100, 200)]
print(my_list)

print("#"*40, end="\n\n")
#################################

print("list PART-2")
print("Indexing is similar to strings")
print("-"*20)
# ---------------

# any type of values we can keep
my_list = [10, 12.5, "python", "java", (100, 200)]
print("my_list:", my_list, end="\n\n")

print("0th element:", my_list[0])
print("1st element:", my_list[1])
print("2nd element:", my_list[2])
print("3rd element:", my_list[3])
print("4th element:", my_list[4])

print("#"*40, end="\n\n")
#################################

print("list PART-3")
print("Methods present in 'list' class")
print("-"*20)
# ---------------

print(dir(my_list))
# OR
# print(dir(list))

print("#"*40, end="\n\n")
#################################

print("list PART-4")
print("count and index method")
print("-"*20)
# ---------------

my_list = [10, 12.5, "python","python","python","python", "java", (100, 200)]
print("my_list:", my_list, end="\n\n")

count_of_python = my_list.count("python") # 4
print("count_of_python:", count_of_python, end="\n\n")

index_of_python = my_list.index("python") # 1st occurance, 2
print("index_of_python:", index_of_python, end="\n\n")

print("#"*40, end="\n\n")
#################################

print("list PART-5")
print("ADD/REMOVE/UPDATE")
print("-"*20)
# ---------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list:", my_list, end="\n\n")

# ADD
my_list.append("emp-6")
print("my_list after appending emp-6:", my_list, end="\n\n")

# Update
my_list[1] = "emp-20"
print("my_list after updating emp-2 to 20:", my_list, end="\n\n")

# Delete
my_list.pop(2)
print("my_list after deleting value at index-2 :", my_list, end="\n\n")

print("#"*40, end="\n\n")
#################################