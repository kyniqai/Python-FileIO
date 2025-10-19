# Lab30MemoryMappedFile.py
# Title: Memory-Mapped File Reading Using mmap
# Purpose: Demonstrate how to use the mmap module to memory-map a file and read its content.
import mmap  # Import mmap module for memory-mapped file access
# Open the file "sample.txt" in read-only binary mode
with open('sample.txt', 'rb') as file:  # Open file for memory mapping
    # Memory-map the file, size 0 means whole file
    with mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as mm:  # Create memory map for file
        # Read from the memory-mapped file
        content = mm.read().decode('utf-8')  # Read and decode content from memory map
        print(content)  # Print the memory-mapped file content