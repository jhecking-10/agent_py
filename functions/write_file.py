import os

from openai.types import chat

schema_write_file: chat.ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specifed file (creates one if it doesn't already exist",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to get file from, relative to working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to add to file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_dir: str, file_path: str, content: str) -> str:
    try:
        absolute_path: str = os.path.abspath(working_dir)
        target_file: str = os.path.normpath(os.path.join(absolute_path, file_path))
        common_path: str = os.path.commonpath([absolute_path, target_file])
    except OSError as e:
        return f"    Error: {e.strerror}"

    if common_path != absolute_path:
        return f'    Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_file):
        return f'    Error: Cannot write to "{file_path}" as it is a directory'

    # creates abspath to directory if it doesn't already exist
    os.makedirs(working_dir, exist_ok=True)

    with open(f"{target_file}", "w") as f:  # creates or overwrites target file
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


def main() -> None:
    print(
        write_file(
            input("Enter desired directory: "),
            input("Enter desired file name: "),
            input("Enter desired content: "),
        )
    )


if __name__ == "__main__":
    main()
