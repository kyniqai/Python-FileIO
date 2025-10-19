# Lab08PathlibUsage.py
# Title: File Operation Using pathlib
# Purpose: Demonstrate how to use pathlib for file system path operations.
from pathlib import Path  # Import the Path class from pathlib module
# Define the path to the file using pathlib
file_path = Path('sample.txt')  # Create a Path object for the file
# Check if the file exists using pathlib
if file_path.exists():  # Check if file exists
    print(f"{file_path} exists using pathlib.")  # Print file existence
else:
    print(f"{file_path} does not exist using pathlib.")  # Print file non-existence