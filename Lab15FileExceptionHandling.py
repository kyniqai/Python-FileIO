# Lab15FileExceptionHandling.py
# Title: File Exception Handling
# Purpose: Demonstrate how to handle file exceptions using try/except blocks.
# Attempt to open a non-existent file
try:  # Begin try block to catch file exceptions
    file = open('non_existent.txt', 'r')  # Try to open a file that does not exist
    content = file.read()  # Attempt to read content
    file.close()  # Close the file if opened
except FileNotFoundError as e:  # Catch file not found error
    print("File not found, please check the file path.")  # Inform user of the error