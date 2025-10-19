# Lab06UsingWithStatement.py
# Title: Using with Statement for File Operations
# Purpose: Demonstrate the benefit of using the "with" statement for handling file operations.
# Using the "with" statement to open and automatically close the file
with open('sample.txt', 'r') as file:  # Open file in context manager
    # Read the file content
    content = file.read()  # Read entire content safely
    # Print the read content
    print(content)  # Output content within the context manager