import os

from openai.types.chat import ChatCompletionToolParam

schema_get_files_info: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path_working = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path_working, directory))
        is_valid_dir = (
            os.path.commonpath([abs_path_working, target_dir]) == abs_path_working
        )

        if not is_valid_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        dir_items: list[
            tuple[str, int, bool]
        ] = []  # list of items in the target directory
        dir_names: list[str] = os.listdir(
            target_dir
        )  # list of names of the items in the target directory
        for item in dir_names:
            size = os.path.getsize(os.path.join(target_dir, item))
            is_dir = os.path.isdir(os.path.join(target_dir, item))
            dir_items.append((item, size, is_dir))

        items_str = ""
        for item in dir_items:
            items_str += (
                f"- {item[0]}: file_size={item[1]!s} bytes, is_dir={item[2]!s}\n"
            )

        return items_str

    except Exception as e:  # noqa: BLE001
        return f"Error: {e}"
