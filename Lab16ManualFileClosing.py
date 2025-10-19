# Lab16ManualFileClosing.py
# Title: Manual File Closing
# Purpose: Demonstrate how to manually close a file if not using a with statement.
# Open the file "output.txt" for reading
file = open('output.txt', 'r')  # Open file in read mode
# Read a line from the file
line = file.readline()  # Read a single line from the file
print(line)  # Output the read line
# Manually close the file to free up system resources
file.close()  # Close the file