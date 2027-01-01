import os
import sys

from openai.types import chat

sys.path.append("../agent_py")

from validate_path import validate_path

schema_get_files_info: chat.ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, target_directory: str = ".") -> str:
    path_to_target: str = validate_path(working_directory, target_directory)
    files_info: list[str] = []

    # OSError handles PermissionError, FileNotFoundError, or NotADirectoryError
    # potentially raised by os.listdir() or os.path.getsize()

    try:
        dir_items: list[str] = os.listdir(path_to_target)
        for item in dir_items:
            abs_item: str = os.path.join(path_to_target, item)
            try:
                item_size: int = os.path.getsize(abs_item)
            except OSError as e:
                files_info.append(f"  - {item}: Error: {e.strerror}")
                continue
            files_info.append(
                f"  - {item}: file_size={item_size} bytes, is_dir={os.path.isdir(abs_item)}"
            )
    except OSError as e:
        return f"Error: {e}"

    return "\n".join(files_info)


def main() -> None:
    try:
        working: str = input("Working: ")
        target: str = input("Target: ")
        result: str = get_files_info(working, target)
        print(result)
    except KeyboardInterrupt:
        print("\nError: User canceled program execution")


if __name__ == "__main__":
    main()
