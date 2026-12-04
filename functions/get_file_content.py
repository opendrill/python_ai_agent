import os

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Outputs the contents of a specified file, this is relative to the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file": {
                    "type": "string",
                    "description": "File to output the contents of, this is relative to the working directory. The default directory is the working directory.",
                },
            "required": ["file"],
            },
        },
    },
}

def get_file_content(working_directory: str, file: str) -> str:
    #checks again
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, file)
        target_path = os.path.normpath(joined_path)
        #Check if it is within the scope of working dir
        in_working_dir = os.path.commonpath([absolute_path, target_path]) == absolute_path #evaluate the common path against the absolute path to get a bool value
        if not in_working_dir:
            return f'Error: Cannot read "{file}" as it is outside the permitted working directory'
        #Check if it is a file
        is_file = os.path.isfile(target_path)
        if not is_file:
            return f'Error: File not found or is not a regular file: "{file}"'
        max_chars = 10000
        with open(target_path, "r") as f: #"r" means read only
            file_content = f.read(max_chars)
            if f.read(1):
                file_content += f'[...File "{file}" truncated at {max_chars} characters]' #we append this
        return file_content
    except Exception as e:
        return f"Error: {e}"