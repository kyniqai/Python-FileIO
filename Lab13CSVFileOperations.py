# Lab13CSVFileOperations.py
# Title: Reading and Writing CSV Files
# Purpose: Demonstrate how to write to and read from a CSV file using the csv module.
import csv  # Import csv module for CSV file operations
# Define the CSV file name
csv_file = 'data.csv'  # CSV file where data will be stored
# Write data to CSV file
with open(csv_file, 'w', newline='') as file:  # Open CSV file for writing
    writer = csv.writer(file)  # Create CSV writer object
    writer.writerow(['Name', 'Age', 'City'])  # Write header row
    writer.writerow(['Alice', '30', 'New York'])  # Write first data row
    writer.writerow(['Bob', '25', 'Los Angeles'])  # Write second data row
# Read data from CSV file
with open(csv_file, 'r') as file:  # Open CSV file for reading
    reader = csv.reader(file)  # Create CSV reader object
    for row in reader:  # Iterate over each row in the CSV file
        print(row)  # Print each row of CSV data