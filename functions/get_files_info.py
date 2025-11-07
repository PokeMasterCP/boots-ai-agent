import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    path = os.path.abspath(os.path.join(working_directory, directory))
    boundary = os.path.abspath(working_directory)

    # Ensure requested path is within working directory
    if not path.startswith(boundary):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(path):
        return f"Error {directory} is not a directory"

    try:
        files_info = []
        for filename in os.listdir(path):
            is_dir = os.path.isdir(f"{path}/{filename}")
            file_size = os.path.getsize(f"{path}/{filename}")
            files_info.append(f"- {filename}: file_size={file_size} is_dir={is_dir}\n")

        return "".join(files_info)
    except Exception as e:
        return f"Error: {e}"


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