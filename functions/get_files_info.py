import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        absolute_path = os.path.abspath(full_path)
        info = ""

        if directory == ".":
            info += "Result for current directory:"
        else:
            info += f"Result for '{directory}' directory:"


        if working_directory not in absolute_path:
            raise Exception(f'Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(full_path):
            raise Exception(f'"{directory}" is not a directory')


        list_dir = os.listdir(full_path)
        for file in list_dir:
            file_size = os.path.getsize(full_path + f"/{file}")
            is_dir = os.path.isdir(full_path + f"/{file}")
            info += f"\n - {file}: file_size={file_size} bytes, is_dir={is_dir}"
        return info
    except Exception as e:
        print(info)
        print(f"    Error: {e}")

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)