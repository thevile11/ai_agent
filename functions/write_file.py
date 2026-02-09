import os

def write_file(working_directory, file_path, content):
    try:
        workdir_path = os.path.abspath(working_directory)
        filepath_abs = os.path.normpath(os.path.join(workdir_path, file_path))
        

        if os.path.commonpath([workdir_path,filepath_abs]) != workdir_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if  os.path.isdir(filepath_abs):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.abspath(os.path.dirname(filepath_abs)),exist_ok=True)

        with open(filepath_abs,"w") as f:
            if f.write(content):
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

        
    except Exception as e:
        return f'Error writing to file "{file_path}": {e}'