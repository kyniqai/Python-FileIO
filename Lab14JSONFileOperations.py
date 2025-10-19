# Lab14JSONFileOperations.py
# Title: JSON File Operations
# Purpose: Demonstrate how to write to and read from a JSON file using the json module.
import json  # Import json module for JSON file operations
# Define some data to be stored in JSON format
data = {  # Create a dictionary with sample data
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
# Define the JSON file name
json_file = 'data.json'  # JSON file where data will be stored
# Write the data to the JSON file
with open(json_file, 'w') as file:  # Open JSON file for writing
    json.dump(data, file, indent=4)  # Write JSON data with indentation for readability
# Read the data back from the JSON file
with open(json_file, 'r') as file:  # Open JSON file for reading
    loaded_data = json.load(file)  # Load JSON data into a Python dictionary
print(loaded_data)  # Print the loaded JSON data