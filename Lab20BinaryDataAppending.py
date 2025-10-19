# Lab20BinaryDataAppending.py
# Title: Appending Binary Data
# Purpose: Demonstrate how to append binary data to an existing binary file.
# Data to append in binary form
binary_data = bytes([10, 20, 30, 40])  # Create a bytes object with sample numeric values
# Open the binary file "binary_output.bin" in append binary mode
with open('binary_output.bin', 'ab') as file:  # Open binary file for appending
    file.write(binary_data)  # Append the binary data to the file
print("Appended binary data to binary_output.bin.")  # Confirm binary data append