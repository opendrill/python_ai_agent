import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory, this is relative to the working directory. The file information given is; the file name, the file size, and whether or not it's a directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, this is relative to the working directory. The default directory is the working directory.",
                },
            "required": ["directory"],
            },
        },
    },
}

#Restricting what directories and files the LLM can interact with.
#Working_directory is the scope the LLM can do things within.
#directory is the specific directory to look for.
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, directory)
        target_dir_path = os.path.normpath(joined_path)
        #check if target is inside working dir
        in_working_dir = os.path.commonpath([absolute_path, target_dir_path]) == absolute_path #returns bool value
        if not in_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        #check if the target is a dir
        target_is_dir = os.path.isdir(target_dir_path) #returns bool value
        if not target_is_dir:
            return f'Error: "{directory}" is not a directory'
        #iterate through files in the target directory and return info about them.
        items = []
        for item in os.listdir(target_dir_path):
            try:
                item_path = os.path.join(target_dir_path, item)
                item_size = os.path.getsize(item_path)
                item_is_dir = os.path.isdir(item_path)
                items.append(f"- {item_path}: file_size={item_size}, is_dir={item_is_dir}") #build a line summarising, for each item in the target dir
            except Exception as e:
                return f"Error: {e}"
        return "\n".join(items)
    except Exception as e:
        return f'Error: {e}'