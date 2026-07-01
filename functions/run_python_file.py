import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        path = os.path.abspath(working_directory)
        full_path = os.path.join(path, file_path)
        norm_path = os.path.abspath(os.path.normpath(full_path))
        validation_target = os.path.commonpath([path, norm_path]) == path
    except:
        return f'Error: library function failure'
    
    if validation_target == False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
    if os.path.isfile(norm_path) != True:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if file_path[-3::] != ".py":
        return f'Error: "{file_path}" is not a Python file'
    
    if validation_target: 
        try:
            command = ["python", norm_path]
            
            if args != None:
                command.extend(args)

            execute = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)

            output = []

            if execute.returncode != 0:
                output.append(f"Process exited with code {execute.returncode}")
            
            if len(execute.stdout) > 0 and len(execute.stderr) > 0:
                output.append("No output produced")
            else:
                output.append(f"STDOUT: {execute.stdout}")
                output.append(f"STDERR: {execute.stderr}")
            
            return "\n".join(output)
        except:
            return f'Error: executing Python file: {file_path}'


