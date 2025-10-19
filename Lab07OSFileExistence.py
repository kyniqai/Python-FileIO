# Lab07OSFileExistence.py
# Title: File Existence Check Using os Module
# Purpose: Demonstrate how to check if a file exists using the os.path module.
import os  # Import the os module for operating system interaction
# Specify file name to check existence
filename = 'sample.txt'  # Define the file name to check
# Check if the file exists
if os.path.exists(filename):  # Evaluate if file exists
    print(f"{filename} exists.")  # Print that file exists
else:
    print(f"{filename} does not exist.")  # Print that file does not exist