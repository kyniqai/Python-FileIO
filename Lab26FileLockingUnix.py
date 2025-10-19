# Lab26FileLockingUnix.py
# Title: File Locking Using fcntl (Unix)
# Purpose: Demonstrate how to use file locking in Unix using the fcntl module.
import fcntl  # Import fcntl module for file locking on Unix systems
# Open a file for reading and writing
with open('locked_file.txt', 'w+') as file:  # Open/create file that supports locking
    try:
        # Acquire an exclusive lock on the file
        fcntl.flock(file, fcntl.LOCK_EX)  # Lock the file exclusively
        file.write("This file is locked while being processed.\n")  # Write to the locked file
        print("File is locked and written to.")  # Confirm that the file is locked and written
    finally:
        # Release the lock on the file
        fcntl.flock(file, fcntl.LOCK_UN)  # Unlock the file
        print("File lock released.")  # Inform that the file lock has been released