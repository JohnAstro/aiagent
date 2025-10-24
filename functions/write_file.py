import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(working_directory, file_path))

        # ensure target is within working directory
        if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # ensure parent directories exist
        parent = os.path.dirname(target_abs)
        if parent and not os.path.exists(parent):
            os.makedirs(parent, exist_ok=True)

        # write/overwrite content
        with open(target_abs, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write or overwrite file from, relative to the working directory. If not provided, raises a TypeError",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write or overwrite in the file, relative to the working directory. If not provided, raises a TypeError",
            )
        },
    ),
)