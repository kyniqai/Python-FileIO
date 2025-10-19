# Lab12MoveFileShutil.py
# Title: Moving Files Using shutil
# Purpose: Demonstrate how to move (or rename) a file using the shutil module.
import shutil  # Import shutil for file movement
# Define the source file and the target file (or directory)
src = 'sample_copy.txt'  # Source file name
dst = 'moved_sample.txt'  # Destination file name after moving
# Move the source file to the destination using shutil.move
shutil.move(src, dst)  # Move (or rename) the file
print(f"Moved {src} to {dst}.")  # Confirm file move