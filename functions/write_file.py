import os
from google.genai import types

from functions.paths import resolve_in_working_dir

def write_file(working_dir, file_path, content):
    requested_file, _ = resolve_in_working_dir(working_dir, file_path)
    if requested_file is None:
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