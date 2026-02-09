import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
        try:
            workdir_path = os.path.abspath(working_directory)
            filepath_abs = os.path.normpath(os.path.join(workdir_path, file_path))

            if os.path.commonpath([workdir_path,filepath_abs]) != workdir_path:
                return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
            if not os.path.isfile(filepath_abs):
                return f'Error: "{file_path}" does not exist or is not a regular file'
            
            if not filepath_abs.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file'
        
            command = ["python", filepath_abs]

            if args:
                command.extend(args)
                 

            completed = subprocess.run(command,text=True,timeout=30,capture_output=True,cwd=workdir_path)

            output = []

            if completed.returncode != 0:
                output.append(f"Process exited with code {completed.returncode}")
            if not completed.stdout and not completed.stderr:
                output.append("No output produced")
            if completed.stdout:
                output.append(f"STDOUT:\n{completed.stdout}")
            if completed.stderr:
                output.append(f"STDERR:\n{completed.stderr}")
            
            return "\n".join(output)
        
        except Exception as e:
             return f"Error: executing Python file: {e}"
