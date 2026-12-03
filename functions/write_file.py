import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, file_path)
        target_path = os.path.normpath(joined_path)
        #
        in_working_dir = os.path.commonpath([absolute_path, target_path]) == absolute_path
        if not in_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        #
        is_dir = os.path.isdir(target_path)
        if is_dir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        #make sure necessary dirs exist
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        with open(target_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"