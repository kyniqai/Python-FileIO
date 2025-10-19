# Lab04BinaryFileWriting.py
# Title: Binary File Writing
# Purpose: Demonstrate how to write binary data to a file.
# Data to be written in binary mode
data = bytes([120, 3, 255, 0, 100])  # Create a bytes object with integer values
# Open a file "binary_output.bin" in binary write mode
file = open('binary_output.bin', 'wb')  # Open binary file for writing
# Write the binary data to the file
file.write(data)  # Write the bytes to the file
# Close the binary file
file.close()  # Close file to save changes