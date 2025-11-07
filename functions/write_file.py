import os
from google.genai import types

def write_file(working_dir, file_path, content):
    requested_file = os.path.abspath(os.path.join(working_dir, file_path))
    boundary = os.path.abspath(working_dir)

    if not requested_file.startswith(boundary):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        with open(requested_file, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

### Scheme ###
schema_write_file = types.FunctionDeclaration(
name="write_file",
description="Write to a file, constrained to the working directory.",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The file to write content to.",
        ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="The content to write."
        )
    },
),
)