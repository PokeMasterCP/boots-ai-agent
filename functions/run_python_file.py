import os
import subprocess
from google.genai import types

def run_python_file(working_dir, file_path, args=[]):
    requested_file = os.path.abspath(os.path.join(working_dir, file_path))
    boundary = os.path.abspath(working_dir)

    if not requested_file.startswith(boundary):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(requested_file):
        return f'Error: File "{file_path}" not found.'
    
    if not requested_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        args.insert(0, 'python3')
        args.insert(1, requested_file)
        completed_process = subprocess.run(
                                        args,
                                        timeout=30,
                                        capture_output=True,
                                        cwd=boundary)
        output = f"STDOUT: {completed_process.stdout} STDERR: {completed_process.stderr}"
        if completed_process.returncode != 0:
            return f'{output}\nProcess Exited with code {completed_process.returncode}'
        elif completed_process.stdout == None:
            return 'No output produced'
        else:
            return output 
    
    except Exception as e:
        return f'Error: executing Python file: {e}'
    
### Schema ####
schema_run_python_file = types.FunctionDeclaration(
name="run_python_file",
description="Run the python file, constrained to the working directory.",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The python file to run.",
        ),
        "args": types.Schema(
            type=types.Type.STRING,
            description="Arguments to pass to the python script."
        )
    },
),
)