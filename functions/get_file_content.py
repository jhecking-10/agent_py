import sys

from openai.types import chat

sys.path.append("../agent_py")

from config import MAX_CHARS
from validate_path import validate_path

schema_get_file_content: chat.ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "List contents of a desired file in a specified working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "target_file": {
                    "type": "string",
                    "description": "Directory path to get file from (relative to the working directory)",
                },
            },
            "required": ["target_file"],
        },
    },
}


def get_file_content(working_directory: str, target_file: str) -> str:
    file_path: str = validate_path(working_directory, target_file)

    # reads file and returns contents (10,000 chars max)
    try:
        with open(file_path) as file:
            content: str = file.read(MAX_CHARS)
            # checks if characters exist past set limit
            if file.read(1):
                content += f'Error: [...File "{file_path}" truncated at {MAX_CHARS:,} characters]'
            return content
    except OSError as e:
        return f"Error: {e}"


def main() -> None:
    try:
        working: str = input("Working: ")
        target: str = input("Target: ")
        result: str = get_file_content(working, target)
        print(result)
    except KeyboardInterrupt:
        print("\nError: User canceled program execution")


if __name__ == "__main__":
    main()
