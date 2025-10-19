# Lab23FileTraversalOsWalk.py
# Title: Directory Traversal Using os.walk
# Purpose: Demonstrate how to traverse a directory tree and print file information using os.walk.
import os  # Import os module for directory traversal
# Define the directory to traverse
directory = '.'  # Set directory to current directory
# Walk through the directory tree
for root, dirs, files in os.walk(directory):  # Iterate over each directory and file
    print("Directory:", root)  # Print the current directory path
    for file in files:  # Iterate over each file in the directory
        print(" -", file)  # Print the file name