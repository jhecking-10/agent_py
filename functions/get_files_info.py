import os

# Helpful library functions (Taken from Build an AI Agent CH2):
# os.path.abspath(): Get an absolute path from a relative path
# os.path.join(): Join two paths together safely (handles slashes)
# os.path.normpath(): Normalize a path (handles things like ..)
# os.path.commonpath(): Get the common sub-path shared by multiple paths
# os.path.isdir(): Check if a path points to an existing directory
# os.path.getsize(): Get the size of a file (in bytes)
# os.listdir(): List the contents of a directory


def get_absolute_path(working_dir: str) -> str:
    return os.path.abspath(working_dir)


def set_path_to_target(absolute_path: str, target_dir: str) -> str:
    return os.path.normpath(os.path.join(absolute_path, target_dir))


def validate_path(working_dir: str, target_dir: str = ".") -> str:
    absolute_path: str = get_absolute_path(working_dir)
    path_to_target: str = set_path_to_target(absolute_path, target_dir)
    try:
        is_valid_target: bool = (
            os.path.commonpath([absolute_path, path_to_target]) == absolute_path
        )
        if not is_valid_target:
            raise PermissionError
        if not os.path.isdir(path_to_target) or target_dir == "":
            raise NotADirectoryError

    except PermissionError:
        return f'Error: "{target_dir}" is outside the permitted working directory'
    except NotADirectoryError:
        return f'Error: "{target_dir}" is not a directory'

    return f'Success: "{target_dir}" is within the working directory'


def get_files_info() -> None:
    pass


def main() -> None:
    pass


if __name__ == "__main__":
    main()
