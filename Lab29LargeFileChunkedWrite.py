# Lab29LargeFileChunkedWrite.py
# Title: Writing Large Files in Chunks
# Purpose: Demonstrate how to write a large amount of data to a file in chunks.
# Define the output file name
output_file = 'large_file.txt'  # File to store large data
# Open the file for writing large data
with open(output_file, 'w') as file:  # Open the output file in write mode
    # Write data in chunks
    for i in range(1, 11):  # Loop to simulate chunked writing (10 chunks)
        chunk = f"Chunk {i}: " + "x" * 50 + "\n"  # Create a chunk of text data
        file.write(chunk)  # Write the chunk to file
        print(f"Wrote chunk {i}")  # Print confirmation for each chunk