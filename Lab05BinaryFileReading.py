# Lab05BinaryFileReading.py
# Title: Binary File Reading
# Purpose: Demonstrate how to read binary data from a file.
# Open the binary file "binary_output.bin" in binary read mode
file = open('binary_output.bin', 'rb')  # Open binary file for reading
# Read the binary content from the file
data = file.read()  # Read all binary data
# Print out the binary data
print(data)  # Output binary data to console
# Close the binary file
file.close()  # Close file after reading