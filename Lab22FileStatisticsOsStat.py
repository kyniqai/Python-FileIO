# Lab22FileStatisticsOsStat.py
# Title: File Statistics Using os.stat
# Purpose: Demonstrate how to retrieve file statistics like size and modification time using os.stat.
import os  # Import os module for file statistics
# Specify the file to get statistics
filename = 'sample.txt'  # Define file name
stats = os.stat(filename)  # Retrieve file statistics
# Print file size and last modification time
print(f"File Size: {stats.st_size} bytes")  # Output file size in bytes
print(f"Last Modified: {stats.st_mtime}")  # Output last modified time (epoch)