import os
from google.genai import types

from config import MAX_CHARACTERS

def get_file_content(working_dir, file_path):
    requested_file = os.path.abspath(os.path.join(working_dir, file_path))
    boundary = os.path.abspath(working_dir)

    if not requested_file.startswith(boundary):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(requested_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(requested_file, "r") as f:
            file_contents = f.read(MAX_CHARACTERS)
        
        if len(file_contents) == MAX_CHARACTERS:
            file_contents += f'[...File "{file_path}" truncated at 10000 characters]'
        
        return file_contents
    except Exception as e:
        return f'Error: {e}'
    
schema_get_file_content = types.FunctionDeclaration(
name="get_file_content",
description="Print the contents of a file, constrained to the working directory.",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The file to print the contents of.",
        ),
    },
),
)