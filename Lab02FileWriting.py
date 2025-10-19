# Lab02FileWriting.py
# Title: Basic File Writing
# Purpose: Demonstrate how to create a new file and write text content to it.
# Open a file "output.txt" in write mode (creates file if not exists)
file = open('output.txt', 'w')  # Open file for writing
# Write some text to the file
file.write("This is a basic file writing example.\n")  # Write a line of text
# Write another line to the file
file.write("Writing data into a file in Python.\n")  # Write another line of text
# Close the file after writing
file.close()  # Close the file to save changes