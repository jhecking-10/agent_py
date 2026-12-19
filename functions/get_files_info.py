import os

# Helpful library functions (Taken from Build an AI Agent CH2, L2):
# os.path.abspath(): Get an absolute path from a relative path
# os.path.join(): Join two paths together safely (handles slashes)
# os.path.normpath(): Normalize a path (handles things like ..)
# os.path.commonpath(): Get the common sub-path shared by multiple paths
# os.path.isdir(): Check if a path points to an existing directory


def get_files_info(working_directory: str, directory: str = ".") -> str:
    absolute_path: str = os.path.abspath(working_directory)
    target_directory: str = os.path.normpath(os.path.join(absolute_path, directory))
    valid_target: bool = (
        os.path.commonpath([absolute_path, target_directory]) == absolute_path
    )
    if not valid_target:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_directory):
        return f'Error: "{directory}" is not a directory'
    return f'Success: "{directory}" is within the working directory'


def main() -> None:
    pass


if __name__ == "__main__":
    main()
