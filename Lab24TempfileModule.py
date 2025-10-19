# Lab24TempfileModule.py
# Title: Using tempfile Module
# Purpose: Demonstrate how to create and automatically remove temporary files using the tempfile module.
import tempfile  # Import tempfile module for temporary file operations
# Create a temporary file using NamedTemporaryFile
with tempfile.NamedTemporaryFile(mode='w+t', delete=True) as tmp:  # Create temporary file that will auto-delete
    tmp.write("Temporary file content.\n")  # Write data into the temporary file
    tmp.seek(0)  # Reset file pointer to the beginning
    content = tmp.read()  # Read the content from the temporary file
    print("Temporary file content:")  # Print header for temporary content
    print(content)  # Output the temporary file content