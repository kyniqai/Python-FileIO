# Lab25LoggingModuleFileOutput.py
# Title: Log File Writing Using Logging Module
# Purpose: Demonstrate how to log messages into a file using the Python logging module.
import logging  # Import logging module for log operations
# Configure logging to write messages to a file
logging.basicConfig(filename='app.log', level=logging.DEBUG, format='%(asctime)s %(levelname)s:%(message)s')
# Log various levels of messages
logging.debug("Debug message: Application startup.")  # Log a debug message
logging.info("Info message: Running file operations demo.")  # Log an informational message
logging.warning("Warning message: Low disk space warning.")  # Log a warning message
logging.error("Error message: File not found.")  # Log an error message
logging.critical("Critical message: Application crash imminent!")  # Log a critical message
print("Logged messages to app.log.")  # Inform the user of logging completion