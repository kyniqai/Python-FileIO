# Lab17FilePointerManipulation.py
# Title: File Pointer Manipulation
# Purpose: Demonstrate how to manipulate the file pointer using seek() and tell().
# Open the file "sample.txt" in read mode
with open('sample.txt', 'r') as file:  # Open file using context manager
    pos_initial = file.tell()  # Get the initial position of the file pointer
    print(f"Initial pointer position: {pos_initial}")  # Print initial pointer position
    file.read(5)  # Read the first 5 characters from the file
    pos_after = file.tell()  # Get the pointer position after reading
    print(f"Pointer position after reading 5 characters: {pos_after}")  # Print new pointer position
    file.seek(0)  # Reset the pointer to the beginning of the file
    print("Pointer reset to beginning of file.")  # Confirm pointer reset