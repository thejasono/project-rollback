# utils.py

import os
import zipfile
from pathlib import Path
# Notes/Advice to Future Self

def is_zipfile(file_path):
    """Check if the given file is a ZIP archive."""
    return zipfile.is_zipfile(file_path)

def get_output_path(input_path, output_dir="normalized"):
    """
    Generate a safe output path for the normalized file.
    Creates a directory if it doesn't exist.
    """
    os.makedirs(output_dir, exist_ok=True)
    filename = Path(input_path).stem
    extension = Path(input_path).suffix
    output_filename = f"normalized_{filename}{extension}"
    return os.path.join(output_dir, output_filename)
