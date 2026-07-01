import os
from google.genai import types

'''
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
'''
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        path = os.path.abspath(working_directory)
        full_path = os.path.join(path, directory)
        norm_path = os.path.normpath(full_path)
        #target = os.path.normpath(os.path.join(os.path.abspath(working_directory), directory))
        validation_target = os.path.commonpath([path, norm_path]) == path
    except:
        return f'Error: library function failure'
    
    if validation_target == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
    if os.path.isdir(norm_path) != True:
        return f'Error: "{directory}" is not a directory'
    
    if validation_target: 
        #return f'Success: "{directory}" is within the working directory'
        dir_list = os.listdir(norm_path)
        contents = []
        for item in dir_list:
            contents.append(f"- {item}: file_size={os.path.getsize(os.path.join(norm_path, item))} bytes, is_dir={os.path.isdir(os.path.join(norm_path, item))}")
        return "\n".join(contents)