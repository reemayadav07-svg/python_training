"""
While-loop: We can execute the loop till the given condition is true.
"""

print("While loop example:")
print("-"*20)
# ---------------

x = 0
while x < 10:
    print(x)
    x += 1

print("#"*40, end="\n\n" )
#################################
print("'break-statement': manually while-loop")
print("-"*20)
# ---------------

my_list = [1, 2, 3]
print("my_list", my_list, end="\n\n")

index_no = 0
while index_no < len(my_list):
    i = my_list[index_no]
    index_no += 1
    print("Value of i is:", i)
    if i == 2:
        print("Got value 2, so manually ending while-loop using 'break-statement'")
        break

# for i in my_list:
#     print("Value of i is:", i)
#     if i == 2:
#         print("Got value 2, so manually ending for-loop using 'break-statement'")
#         break

print("#"*40, end="\n")
#################################
print("'continue-statement': skip iteration")
print("-"*20)
# ---------------

my_list = [1, 2, 3, 2, 4, 2, 5, 2, 6]
print("my_list", my_list, end="\n\n")

# We want value other than 2
index_no = 0
while index_no < len(my_list):
    i = my_list[index_no]
    index_no += 1
    if i == 2:
        print("Got value 2, so going to skip iteration")
        continue
    print("Value of i is:", i)

# We want value other than 2
# for i in my_list:
#     if i == 2:
#         print("Got value 2, so going to skip iteration")
#         continue
#     print("Value of i is:", i)

print("#"*40, end="\n\n")
#################################
print("using 'while-else' block")
print("Check are there any even number in the list")
print("print FOUND or NOT FOUND")
print("-"*20)
# ---------------

my_list = [1, 3, 2, 5, 3, 7]
print("my_list", my_list, end="\n\n")

index_no = 0
while index_no < len(my_list):
    i = my_list[index_no]
    index_no += 1
    if i%2 == 0:
        print("FOUND Even no:", i)
        break
else:
    print("NOT FOUND")

# for-loop will be having 'else' block
# for i in my_list:
#     if i%2 == 0:
#         print("FOUND Even no:", i)
#         break
# else:
#     print("NOT FOUND")


#1. after for-loop, else block will execute
#2. 'break' will come out from for & else both

print("#"*40, end="\n\n")
#################################