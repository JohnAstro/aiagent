import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        full_path = os.path.join(working_directory, file_path)
        absolute_path = os.path.abspath(full_path)

        if working_directory not in absolute_path:
            raise Exception(f'Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.exists(full_path):
            with open(full_path, "w") as f:
                f.close()
                pass

        with open(full_path, "w") as f:
            f.write(content)
            f.close()

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        print(f"Error: {e}")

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