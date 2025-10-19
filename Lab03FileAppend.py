# Lab03FileAppend.py
# Title: File Appending
# Purpose: Demonstrate how to append text to an existing file without overwriting it.
# Open the file "output.txt" in append mode
file = open('output.txt', 'a')  # Open file for appending
# Append new text to the file
file.write("Appending a new line to the file.\n")  # Append text without overwriting existing content
# Close the file after appending
file.close()  # Close the file to commit changes