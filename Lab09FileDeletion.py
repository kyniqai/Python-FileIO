# Lab09FileDeletion.py
# Title: File Deletion
# Purpose: Demonstrate how to delete a file using the os module.
import os  # Import os module for file system operations
# Define the file name to be deleted
filename = 'temp_file.txt'  # Set file name for deletion
# Create the file first so that deletion can be demonstrated
with open(filename, 'w') as file:  # Create a temporary file
    file.write("This file will be deleted.")  # Write sample text
# Delete the file using os.remove
os.remove(filename)  # Remove the file from the system
print(f"{filename} has been deleted.")  # Confirm deletion