# Lab28BufferedBinaryRead.py
# Title: Buffered Reading in Binary Mode
# Purpose: Demonstrate how to read a binary file in fixed-size chunks (buffered read).
# Define the buffer size
buffer_size = 4  # Set the number of bytes to read at a time
# Open the binary file "binary_output.bin" in binary read mode
with open('binary_output.bin', 'rb') as file:  # Open binary file
    while True:  # Continuously read chunks
        data = file.read(buffer_size)  # Read a fixed-size buffer of data
        if not data:  # If no data is returned, break out of the loop
            break  # End of file reached, break loop
        print(data)  # Print the read chunk of binary data