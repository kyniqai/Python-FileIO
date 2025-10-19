# Lab21FileEncodingErrorHandling.py
# Title: Handling File Encoding Errors
# Purpose: Demonstrate how to handle encoding errors when reading files with incorrect encoding.
try:  # Attempt to open a file with a wrong encoding specification
    with open('utf8_output.txt', 'r', encoding='ascii') as file:  # Open file using ascii encoding
        content = file.read()  # Attempt to read file content
        print(content)  # Print the file content
except UnicodeDecodeError as e:  # Catch encoding errors
    print("Unicode decoding error occurred. Consider using a different encoding.")  # Inform user of the error