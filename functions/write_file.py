import os
import sys

from openai.types import chat

sys.path.append("../agent_py")

from validate_path import validate_path

schema_write_file: chat.ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specifed file or creates one if it doesn't already exist",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to write file (relative to working directory)",
                },
                "content": {
                    "type": "string",
                    "description": "The text content to add to a file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    target_file: str = validate_path(working_directory, file_path)

    # creates abspath to directory if it doesn't already exist
    os.makedirs(working_directory, exist_ok=True)

    try:
        with open(f"{target_file}", "w") as f:  # creates or overwrites target file
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except OSError as e:
        return f"Error: {e}"


def main() -> None:
    try:
        working: str = input("Working: ")
        target: str = input("Target: ")
        content: str = input("Content: ")
        result: str = write_file(working, target, content)
        print(result)
    except KeyboardInterrupt:
        print("\nError: User canceled program execution")


if __name__ == "__main__":
    main()
