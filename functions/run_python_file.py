import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(working_directory, file_path))

        if not target_abs.startswith(wd_abs + os.sep):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(target_abs):
            return f'Error: File "{file_path}" not found.'

        if not target_abs.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        cmd = [sys.executable, os.path.relpath(target_abs, wd_abs)] + list(args)

        completed = subprocess.run(
            cmd,
            timeout=30,
            capture_output=True,
            text=True,
            cwd=wd_abs,
        )

        stdout = completed.stdout or ""
        stderr = completed.stderr or ""
        if not stdout and not stderr:
            return "No output produced."

        result = f"STDOUT: {stdout}\nSTDERR: {stderr}"
        if completed.returncode != 0:
            result += f"\nProcess exited with code {completed.returncode}"
        return result

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run Python file in the specified file path with optional argument(s), constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to run the python file from, relative to the working directory. If not provided, raises a TypeError",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The optional argument(s) to pass to the python file",
            )
        },
    ),
)