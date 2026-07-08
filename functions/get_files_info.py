import os


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["directory"]
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
  try:
    working_dir_abs = os.path.abspath(working_directory)
    # normpath here is required to handle .. so, that the path validation works
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not valid_target_dir:
      return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
  
    if not os.path.isdir(target_dir):
      return f'Error: "{directory}" is not a directory'

    dir_entries = os.scandir(target_dir)
    file_details = ""
    
    for dir_entry in dir_entries:
        file_details += f"- {dir_entry.name}: file_size={dir_entry.stat().st_size} bytes, is_dir={dir_entry.is_dir()}\n"
    
    return file_details

  except Exception as e:
    return f"Error: {e}"
