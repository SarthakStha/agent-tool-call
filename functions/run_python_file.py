import os
import subprocess


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a .py file specified file_path relative to the working directory, optionally also takes a list of str, which are the command line arguments provided to the python script",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to a file, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "Array containing a series of command line arguments that will be passed to the python script. this is an optional parameter",
                    "items": {
                        "type": "string"
                    }
                },
            },
            "required": ["file_path"]
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        file_path_abs = os.path.abspath(os.path.join(working_directory_abs, file_path))
        valid_file = os.path.commonpath([working_directory_abs, file_path_abs]) == working_directory_abs
        if not valid_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
      
        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'
      
        if not file_path_abs.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
      
        command = ["python", file_path_abs]
        if args: 
            command.extend(args)
        result = subprocess.run(command, cwd=working_directory_abs, capture_output=True, timeout=30, text=True)
        
        output = ""
        if result.returncode != 0:
            output = f"Process exited with code {result.returncode}\n"

        if result.stdout:
            output += f"STDOUT: {result.stdout}\n"
        if result.stderr:
            output += f"STDERR: {result.stderr}"
        
        return output if output else "No output produced"
    except Exception as e:
        return f"Error: executing Python file: {e}"
