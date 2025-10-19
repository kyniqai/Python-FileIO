# Lab10FileRenaming.py
# Title: File Renaming
# Purpose: Demonstrate how to rename a file using the os module.
import os  # Import os module for operating system operations
# Create a sample file to rename
old_name = 'old_file.txt'  # Define the old file name
with open(old_name, 'w') as file:  # Create the old file
    file.write("This file will be renamed.")  # Write sample text
# Define the new file name
new_name = 'new_file.txt'  # Define the new file name
# Rename the file using os.rename
os.rename(old_name, new_name)  # Rename the file
print(f"File renamed from {old_name} to {new_name}.")  # Confirm renaming