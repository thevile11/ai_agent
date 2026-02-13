import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get file content in a specified path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        workdir_path = os.path.abspath(working_directory)
        filepath_abs = os.path.normpath(os.path.join(workdir_path, file_path))
        

        if os.path.commonpath([workdir_path,filepath_abs]) != workdir_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(filepath_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        

        with open(filepath_abs, "r") as f:
            content = f.read(MAX_CHARS)       
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
