import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        path = os.path.abspath(working_directory)
        full_path = os.path.join(path, file_path)
        norm_path = os.path.abspath(os.path.normpath(full_path))
        validation_target = os.path.commonpath([path, norm_path]) == path
    except:
        return f'Error: library function failure'
    
    if validation_target == False:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
    if os.path.isdir(norm_path) == True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    if validation_target: 
        os.makedirs(os.path.dirname(norm_path), exist_ok=True)
        with open(norm_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'