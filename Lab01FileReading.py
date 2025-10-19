# Lab01FileReading.py
# Title: Basic File Reading
# Purpose: Demonstrate how to open and read a text file using the basic file operation.
# Open the file "sample.txt" in read mode
file = open('sample.txt', 'r')  # Open file for reading
# Read the contents of the file
content = file.read()  # Read the entire content of the file
# Print the file content
print(content)  # Output the file content to the console
# Close the file after reading
file.close()  # Close the file to free resources