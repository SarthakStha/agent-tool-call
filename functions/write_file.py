import os


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Overwrites the content of the file in a specified file_path relative to the working directory, the file is overwritten with the string provided in the content parameter",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to a file, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "String which will be written to the file in the provided file path",
                },
            },
            "required": ["file_path", "content"]
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
          
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'    
        
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, 'w') as out_file:
            out_file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
