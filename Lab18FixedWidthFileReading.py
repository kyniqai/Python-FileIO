# Lab18FixedWidthFileReading.py
# Title: Fixed-width File Reading
# Purpose: Demonstrate how to parse and read a fixed-width formatted file.
# Assume the file "fixed_width.txt" has fixed width fields: name (10 chars), age (3 chars), city (15 chars)
with open('fixed_width.txt', 'r') as file:  # Open the fixed width file for reading
    for line in file:  # Iterate through each line of the file
        name = line[0:10].strip()  # Extract and strip the name field (first 10 characters)
        age = line[10:13].strip()  # Extract and strip the age field (next 3 characters)
        city = line[13:28].strip()  # Extract and strip the city field (next 15 characters)
        # Print the parsed fields
        print(f"Name: {name}, Age: {age}, City: {city}")  # Output the parsed data