"""
multithreading is NOT parallel in python
"""

"""
multithreading documentation: https://docs.python.org/3/library/threading.html
multiprocessing documentation: https://docs.python.org/3/library/multiprocessing.html
"""

"""
One Process: When we run this program, it will create one-process and it will execute
"""

"""
multithreading: We can split one-process/program into smaller pieces and run parallely, so that
we can increase speed and utilize resources. Each piece of code is called thread
"""

"""
multithreading in python:
    - multithreading is NOT parallel in python, 
    - python-interpreter allows only one thread to execute at a time
    - Internally they implemented some lock to allow one thread at a time
    - This lock is called GLOBAL INTERPRETER LOCK(GIL)
"""

"""
python supports multithreading.
    - multithreading is NOT parallel in python BUT supporting multithreading, 
"""

"""
Where we can use multithreading if not parallel?
Example:
    Doing some i/o operations, file operations, DB operations, any external sources,
    due some reason there may be a delay like delay in reading file, getting data from db etc
    in that case
    if thread is waiting for some resource, during that time interpreter will release the lock
    and it will execute another thread
    
    SO, IN SHORT,
    in multithreading, we are making use of WAITING TIME OF thread which is being executed.
"""

"""
multiprocessing: Use this to make complete parallel
"""
"""
multithreading is NOT parallel in python
"""

"""
multithreading documentation: https://docs.python.org/3/library/threading.html
multiprocessing documentation: https://docs.python.org/3/library/multiprocessing.html
"""

"""
One Process: When we run this program, it will create one-process and it will execute
"""

"""
multithreading: We can split one-process/program into smaller pieces and run parallely, so that
we can increase speed and utilize resources. Each piece of code is called thread
"""

"""
multithreading in python:
    - multithreading is NOT parallel in python, 
    - python-interpreter allows only one thread to execute at a time
    - Internally they implemented some lock to allow one thread at a time
    - This lock is called GLOBAL INTERPRETER LOCK(GIL)
"""

"""
python supports multithreading.
    - multithreading is NOT parallel in python BUT supporting multithreading, 
"""

"""
Where we can use multithreading if not parallel?
Example:
    Doing some i/o operations, file operations, DB operations, any external sources,
    due some reason there may be a delay like delay in reading file, getting data from db etc
    in that case
    if thread is waiting for some resource, during that time interpreter will release the lock
    and it will execute another thread
    
    SO, IN SHORT,
    in multithreading, we are making use of WAITING TIME OF thread which is being executed.
"""

"""
multiprocessing: Use this to make complete parallel
"""

print("WITHOUT using multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)


def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)


L = [10, 20, 30, 40, 50]

my_square_function(L)
my_cube_function(L)

end = time.time()
print("Time taken:", end-start)

print("#"*40, end="\n\n")
#################################

print("USING multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)


def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)


L = [10, 20, 30, 40, 50]

from threading import Thread

thread_1 = Thread(target=my_square_function, args=(L,))
thread_2 = Thread(target=my_cube_function, args=(L,))

thread_1.start() # it calls run() method present in Thread class
# start() will just start the thread goto next line, it will not wait till that thread completes
thread_2.start()
# start() will just start the thread goto next line, it will not wait till that thread completes

thread_1.join() # Wait here, till thread_1 completes its execution
thread_2.join() # Wait here, till thread_2 completes its execution

end = time.time()
print("Time taken:", end-start)

print("#"*40, end="\n\n")
#################################


print("WITH DELAY: WITHOUT using multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)
        time.sleep(0.1)


def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)
        time.sleep(0.1)


L = [10, 20, 30, 40, 50]

my_square_function(L)
my_cube_function(L)

end = time.time()
print("Time taken:", end-start)

print("#"*40, end="\n\n")
#################################

print("WITH DELAY: USING multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)
        time.sleep(0.1)


def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)
        time.sleep(0.1)


L = [10, 20, 30, 40, 50]

from threading import Thread

thread_1 = Thread(target=my_square_function, args=(L,))
thread_2 = Thread(target=my_cube_function, args=(L,))

thread_1.start() # it calls run() method present in Thread class
# start() will just start the thread goto next line, it will not wait till that thread completes
thread_2.start()
# start() will just start the thread goto next line, it will not wait till that thread completes

thread_1.join() # Wait here, till thread_1 completes its execution
thread_2.join() # Wait here, till thread_2 completes its execution

end = time.time()
print("Time taken:", end-start)

print("#"*40, end="\n\n")
#################################