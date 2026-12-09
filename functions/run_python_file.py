import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a specified python file, takes the file's path and arguments for the python file as inputs.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The filepath of the python file that will be ran.",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Arguments to be passed to the function.",
                }
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None):
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, file_path)
        target_path = os.path.normpath(joined_path)
        in_working_dir = os.path.commonpath([absolute_path, target_path]) == absolute_path
        if not in_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        is_file = os.path.isfile(target_path)
        if not is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        is_py = target_path.endswith(".py")
        if not is_py:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args != None:
            command.extend(args)
        result = subprocess.run(command, cwd=os.path.dirname(target_path), timeout=30, capture_output=True, text=True)
        
        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        
        else:
            if result.stdout:
                output.append(f"STDOUT: {result.stdout}")
            if result.stderr:
                output.append(f"STDERR: {result.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
