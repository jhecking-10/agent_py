import os


# from CH2, L2: the target_dir parameter is the relative path within
# the working directory and will be allowed to be chosen by the LLM
def validate_path(working_dir: str, target_dir: str) -> bool | str:
    try:
        absolute_path: str = os.path.abspath(working_dir)
        path_to_target: str = os.path.normpath(os.path.join(absolute_path, target_dir))
        if not os.path.isdir(path_to_target):
            raise NotADirectoryError
        common_subpath: str = os.path.commonpath([absolute_path, path_to_target])
        return common_subpath == absolute_path

    except OSError as e:
        return f"Error: {e!r}"


# the above function only checks that the target directory isn't
# in a location *behind* the working directory
# note: only the os module is viewing actual directories; we're
# just creating desired paths as simple strings


# main for direct testing
def main() -> None:
    try:
        working: str = input("Working: ")
        target: str = input("Target: ")
        print(validate_path(working, target))
    except KeyboardInterrupt:
        print("\nError: User canceled program execution")


if __name__ == "__main__":
    main()
