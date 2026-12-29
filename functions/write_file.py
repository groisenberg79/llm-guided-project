import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs_path, file_path))
        is_valid_path = os.path.commonpath([working_dir_abs_path, target_file]) == working_dir_abs_path

        if not is_valid_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        # so far, we have only manipulated strings standing for paths.
        # now, we actually start to create/modify actual files.

        # create any missing folders (no file created yet) 
        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        # now a file is created `(if it doesn't already exist)`
        with open(target_file, 'w') as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {e}"