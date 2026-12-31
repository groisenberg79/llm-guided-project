import os
import subprocess

from openai.types.chat import ChatCompletionToolParam

schema_run_python_file: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run the python function in the specified file path (which is a relative path to the current directory)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to a given file, relative to a working directory",
                },
                "args": {
                    "type": "array",
                    "description": "Arguments to pass to the function",
                    "items": {
                        "type": "string",
                    },
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        # check validity of the file path
        working_dir_abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs_path, file_path))
        is_valid_dir = (
            os.path.commonpath([working_dir_abs_path, target_file])
            == working_dir_abs_path
        )

        if not is_valid_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args != None:
            command.extend(args)

        # make the function call
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            cwd=working_dir_abs_path,
            timeout=30,
            text=True,
        )

        # collect the data from the resulting object
        output_items = list[str]()
        if result.returncode != 0:
            output_items.append(f"Process exited with code {result.returncode}")
        if result.stdout == "" and result.stderr == "":
            output_items.append("No output produced")
        if result.stdout:
            output_items.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output_items.append(f"STDERR: {result.stderr}")

        return "\n".join(output_items)

    except Exception as e:  # noqa: BLE001
        return f"Error: executing Python file: {e}"
