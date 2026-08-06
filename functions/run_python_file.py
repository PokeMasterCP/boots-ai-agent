import os
import subprocess
import sys
from google.genai import types

from functions.paths import resolve_in_working_dir

def run_python_file(working_dir, file_path, args=None):
    requested_file, _ = resolve_in_working_dir(working_dir, file_path)
    if requested_file is None:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    boundary = os.path.abspath(working_dir)

    if not os.path.exists(requested_file):
        return f'Error: File "{file_path}" not found.'

    if not requested_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    if args is None:
        args = []
    elif isinstance(args, str):
        # The schema declares args as a string, so the model may send just one.
        args = [args]

    command = [sys.executable, requested_file, *args]

    try:
        completed_process = subprocess.run(
                                        command,
                                        timeout=30,
                                        capture_output=True,
                                        text=True,
                                        cwd=boundary)
        stdout = completed_process.stdout
        stderr = completed_process.stderr
        output = f"STDOUT: {stdout} STDERR: {stderr}"
        if completed_process.returncode != 0:
            return f'{output}\nProcess Exited with code {completed_process.returncode}'
        elif not stdout and not stderr:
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