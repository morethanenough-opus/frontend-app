import logging
import os
from datetime import datetime

# Define logger
logger = logging.getLogger(__name__)

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def create_directory(directory_path):
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)
        logger.info(f"Directory created: {directory_path}")
    else:
        logger.info(f"Directory already exists: {directory_path}")

def remove_directory(directory_path):
    if os.path.exists(directory_path):
        try:
            os.rmdir(directory_path)
            logger.info(f"Directory removed: {directory_path}")
        except OSError as e:
            logger.error(f"Error removing directory: {directory_path} - {e}")
    else:
        logger.info(f"Directory does not exist: {directory_path}")

def get_file_extension(file_name):
    return os.path.splitext(file_name)[1]

def get_file_name(file_path):
    return os.path.basename(file_path)

def get_directory_path(file_path):
    return os.path.dirname(file_path)