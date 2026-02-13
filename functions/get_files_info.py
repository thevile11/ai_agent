import os
from google.genai import types



schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):
    try:
        workdir_path = os.path.abspath(working_directory)
        targetdir_path = os.path.normpath(os.path.join(workdir_path,directory))

        if os.path.commonpath([workdir_path,targetdir_path]) != workdir_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(directory):
            return f'Error: "{directory}" is not a directory'
        
        file_list = os.listdir(targetdir_path)
        
        files_info = []

        for file in file_list:
            file_path = os.path.join(targetdir_path,file)
            size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
            files_info.append(f"- {file}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"
        
