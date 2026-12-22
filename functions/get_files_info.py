import os

# Helpful library functions (Taken from Build an AI Agent CH2):
# os.path.abspath(): Get an absolute path from a relative path
# os.path.join(): Join two paths together safely (handles slashes)
# os.path.normpath(): Normalize a path (handles things like ..)
# os.path.commonpath(): Get the common sub-path shared by multiple paths
# os.path.isdir(): Check if a path points to an existing directory
# os.path.getsize(): Get the size of a file (in bytes)
# os.listdir(): List the contents of a directory


def get_files_info(working_dir: str, target: str) -> None:
    absolute_path: str = os.path.abspath(working_dir)
    target_dir: str = os.path.normpath(os.path.join(absolute_path, target))
    common_path: str = os.path.commonpath([absolute_path, target_dir])
    target_name: str = "current" if target == "." else f"'{target}'"

    print(f"Result for {target_name} directory:")

    # validates path or prints error and exits function early
    if common_path != absolute_path:
        print(
            f'    Error: Cannot list "{target}" (outside permitted working directory)'
        )
        return
    if target == "" or not os.path.isdir(target_dir):
        print(f'    Error: Cannot list "{target}" (not a directory)')
        return

    items: list[str] = os.listdir(target_dir)

    for item in items:
        abs_item: str = os.path.join(target_dir, item)
        print(
            f"  - {item}: file_size={os.path.getsize(abs_item)} bytes, is_dir={os.path.isdir(abs_item)}"
        )


def main() -> None:
    current: str = os.getcwd()
    print(f"Working dir: {current}")
    print("Available targets:")
    for dir in os.listdir():
        print(dir)
    target: str = input("Enter name of target directory: ")
    get_files_info(current, target)


if __name__ == "__main__":
    main()
