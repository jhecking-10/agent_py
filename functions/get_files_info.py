import os

from openai.types import chat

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


def get_files_info(working_dir: str, target: str = ".") -> None:
    try:
        absolute_path: str = os.path.abspath(working_dir)
        target_dir: str = os.path.normpath(os.path.join(absolute_path, target))
        common_path: str = os.path.commonpath([absolute_path, target_dir])
    except OSError as e:
        print(f"    Error: {e.strerror}")
        return

    target_name: str = "current" if target == "." else f'"{target}"'

    print(f"Result for {target_name} item:")

    # validates path and continues or prints error and exits function early
    if common_path != absolute_path:
        print(f'    Error: Cannot list "{target}" (outside current working directory)')
        return
    if target == "" or not os.path.isdir(target_dir):
        print(f'    Error: Cannot list "{target}" (not a directory)')
        return

    # OSError handles PermissionError, FileNotFoundError, or NotADirectoryError
    # potentially raised by os.listdir() or os.path.getsize()
    try:
        dir_items: list[str] = os.listdir(target_dir)
    except OSError as e:
        # prints OS's human-readable error string
        print(f"    Error: {e.strerror}")
        return

    for item in dir_items:
        abs_item: str = os.path.join(target_dir, item)
        try:
            item_size: int = os.path.getsize(abs_item)
        except OSError as e:
            print(f"  - {item}: Error: {e.strerror}")
            continue
        print(
            f"  - {item}: file_size={item_size} bytes, is_dir={os.path.isdir(abs_item)}"
        )


def main() -> None:
    current: str = input("Enter path to desired directory: ")
    target: str = input("Enter name of target item: ")
    get_files_info(current, target)


if __name__ == "__main__":
    main()
