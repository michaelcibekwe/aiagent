import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file",
                ),
                description="Optional arguments to pass to the Python file",
            ),
        },
    required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    if not valid_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    command = ["python", target_path]
    if args:
        command.extend(args)
    results = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
    output = ""
    if results.returncode != 0:
        output += f"\nProcess exited with code {results.returncode}"
    if not results.stdout and not results.stderr:
        output += "\nNo output produced"
    else:
        output += f"\nSTDOUT: {results.stdout}"
        output += f"\nSTDERR: {results.stderr}"
    return output