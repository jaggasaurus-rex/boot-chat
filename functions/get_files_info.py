import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if valid_target_dir == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if os.path.isdir(target_dir) == False:
        return f'Error: "{directory}" is not a directory'
    
    dir_files = os.listdir(target_dir)

    results_list = []
    
    for file in dir_files:
        file_path = os.path.normpath(os.path.join(working_dir_abs, file))
        try:
            file_name = str(file)
        except:
            file_name = "an error has occurred with the file name"
        try:
            file_size = os.path.getsize(file_path)
        except:
            file_size = "an error has occurred with the file size"
        is_dir = os.path.isdir(file_path)
        results_list.append(f'- {file_name}: file_size={file_size}, is_dir={is_dir}')
    
 
    
    return "\n".join(results_list) 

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