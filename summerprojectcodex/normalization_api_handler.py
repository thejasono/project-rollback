# normalization_api_handler.py

import os
from werkzeug.utils import secure_filename
from normalizer import normalize_csv_file, normalize_zip_file
from utils import is_zipfile, get_output_path
import tempfile

UPLOAD_FOLDER = 'uploads'
NORMALIZED_FOLDER = 'normalized'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(NORMALIZED_FOLDER, exist_ok=True)

def handle_normalization(file):
    filename = secure_filename(file.filename)
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)

    try:
        if is_zipfile(input_path):
            temp_dir = tempfile.mkdtemp(dir=NORMALIZED_FOLDER)
            files = normalize_zip_file(input_path, temp_dir)
            return {
                "status": "success",
                "message": "File normalized",
                "output_path": files,
            }, 200
        else:
            output_path = get_output_path(input_path)
            if os.path.getsize(input_path) > 50 * 1024 * 1024:
                return {
                    "status": "error",
                    "message": "CSV must be under 50MB"
                }, 400
            normalize_csv_file(input_path, output_path)
            return {
                "status": "success",
                "message": "File normalized",
                "output_path": output_path
            }, 200

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }, 500
