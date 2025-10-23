import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        full_path = os.path.join(working_directory, file_path)
        absolute_path = os.path.abspath(full_path)

        if working_directory not in absolute_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found'
        if not full_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        python_script_args = ["python3", full_path] + args
        completed_process = subprocess.run(args=python_script_args, timeout=30, capture_output=True)
        stdout = completed_process.stdout.decode()
        stderr = completed_process.stderr.decode()
        result = f'STDOUT: {stdout}\nSTDERR: {stderr}\n'

        if not stdout:
            return "No output procuded."
        if completed_process.returncode != 0:
            result += f"Process exited with code {completed_process.returncode}"
            return result
        return result
        
    except Exception as e:
        print(f'Error: executing Python file: {e}')

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run Python file in the specified file path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to run the python file from, relative to the working directory. If not provided, raises a TypeError",
            ),
        },
    ),
)