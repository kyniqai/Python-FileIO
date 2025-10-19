# Lab27LineByLineReading.py
# Title: Reading a File Line by Line
# Purpose: Demonstrate how to read a file line by line efficiently.
# Open the file "sample.txt" for reading
with open('sample.txt', 'r') as file:  # Open file using context manager
    # Iterate over each line in the file
    for line in file:  # Loop through each line
        print(line.strip())  # Print stripped line (removing newline characters)