# Lab19UTF8FileWriting.py
# Title: Writing Files with UTF-8 Encoding
# Purpose: Demonstrate how to write text files using UTF-8 encoding to support multiple languages.
# Open "utf8_output.txt" for writing with UTF-8 encoding
with open('utf8_output.txt', 'w', encoding='utf-8') as file:  # Open file with UTF-8 encoding
    file.write("Hello, world!\n")  # Write standard English text
    file.write("こんにちは世界\n")  # Write Japanese text
    file.write("Привет мир\n")  # Write Russian text
print("Written content to utf8_output.txt with UTF-8 encoding.")  # Confirm file writing