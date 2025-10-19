# Lab11CopyFileShutil.py
# Title: Copying Files Using shutil
# Purpose: Demonstrate how to copy a file using the shutil module.
import shutil  # Import shutil module for high-level file operations
# Define the source file and destination file names
src = 'sample.txt'  # Source file name to be copied
dst = 'sample_copy.txt'  # Destination file name for the copy
# Copy the source file to the destination file using shutil.copyfile
shutil.copyfile(src, dst)  # Perform file copy
print(f"Copied {src} to {dst}.")  # Confirm file copy