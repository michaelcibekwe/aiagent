import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not valid_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    with open(target_file, "r") as f:
        file_content_string = f.read(MAX_CHARS)
        if f.read(MAX_CHARS + 1):
            file_content_string += f'[...File "{file_path}" truncated at 10,000 characters]'
    return file_content_string