"""
logging library:
https://docs.python.org/3/library/logging.html
"""

print("Configure logger")
print("-"*20)
# ---------------

import logging

logging.basicConfig(
filename="my_program_log.log",
    level=logging.DEBUG,
    filemode="w",
    format="%(levelname)s : %(asctime)s : %(filename)s : %(message)s"
)

my_logger = logging.getLogger("my_logger")

print("Configuration Done.. We can use my_logger to capture logs")

print("#"*40, end="\n\n")
#################################

print("Testing my_logger: Writing test messages to log file for testing purposes")
print("-"*20)
# ---------------

my_logger.info("This is a test INFO message")
my_logger.debug("This is a test DEBUG message")
my_logger.error("This is a test ERROR message")
my_logger.critical("This is a test CRITICAL message")
my_logger.warning("This is a test WARNING message")

print("Testing messages are captured in my_program_log.log, Please check")

print("#"*40, end="\n\n")
#################################

print("Using logger in actual program")
print("-"*20)
# ---------------

my_logger.info("Start of the program")

try:
    my_logger.info("Reached try-block")
    my_logger.info("Opening file handle")
    my_file_handle = open(file=r"D:\some\wrong\path.txt", mode="w")
    my_logger.info("File handle opened")
except Exception as e:
    my_logger.info("Reached except-block")
    my_logger.error(f"Not able to open file, Because: {e}")
    my_logger.debug("Not able to open file, May be check the file path provided in open() function")
else:
    my_logger.info("Reached else-block")
    my_logger.info("Started writing to file..")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
    my_logger.info("All write completed")
finally:
    my_logger.info("Reached finally-block")
    try:
        my_logger.info("Closing file handle")
        my_file_handle.close()
        my_logger.info("File handle is closed")
    except Exception as e:
        my_logger.error(f"Not able to close file, Because: {e}")

my_logger.info("End of the program")

print("Program output captured in my_program_log.log, Please check")

print("#"*40, end="\n\n")
#################################


print("This is some other example on reading command line arguments, Not related to logging")
print("-"*20)
# ---------------

import sys
print("Parameter passed in command", sys.argv)

print("#"*40, end="\n\n")
#################################