import os
import sys

sys.path.append("../agent_py")  # access files in parent dir for import

from openai.types import chat

from config import MAX_CHARS

schema_get_file_content: chat.ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Lists contents of a desired file in a specified working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to get file from, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}


def get_file_content(working_dir: str, file_path: str) -> str | None:
    try:
        absolute_path: str = os.path.abspath(working_dir)
        target_file: str = os.path.normpath(os.path.join(absolute_path, file_path))
        common_path: str = os.path.commonpath([absolute_path, target_file])
    except OSError as e:
        return f"    Error: {e.strerror}"

    if common_path != absolute_path:
        return f'    Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'    Error: File not found or is not a regular file: "{file_path}"'

    # reads file and returns contents (10,000 chars max)
    with open(target_file) as file:
        content: str = file.read(MAX_CHARS)
        # checks if chars exist past limit
        if file.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content


def main() -> None:
    print(
        get_file_content(
            input("Enter path to desired directory: "),
            input("Enter path to desired file: "),
        )
    )


if __name__ == "__main__":
    main()
