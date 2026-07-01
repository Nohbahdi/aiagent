import os

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        path = os.path.abspath(working_directory)
        full_path = os.path.join(path, file_path)
        norm_path = os.path.normpath(full_path)
        #target = os.path.normpath(os.path.join(os.path.abspath(working_directory), directory))
        validation_target = os.path.commonpath([path, norm_path]) == path
    except:
        return f'Error: library function failure'
    
    if validation_target == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
    if os.path.isfile(norm_path) != True:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    if validation_target: 
        Max_chars = 10000

        with open(norm_path, "r") as f:
            file_content_string = f.read(Max_chars)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {Max_chars} characters]'
        return file_content_string