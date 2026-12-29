import os


# from CH2, L2: the target_dir parameter is the relative path within
# the working directory and will be allowed to be chosen by the LLM
def validate_path(working_dir: str, target_dir: str) -> bool:
    working_abs_path: str = os.path.abspath(working_dir)
    full_path_to_target: str = os.path.normpath(
        os.path.join(working_abs_path, target_dir)
    )
    if not os.path.isdir(full_path_to_target):
        raise ValueError("Target is not a directory")
    common_subpath: str = os.path.commonpath([working_abs_path, full_path_to_target])
    return common_subpath == working_abs_path


# main for direct testing
def main():
    print(validate_path(input(), input()))


if __name__ == "__main__":
    main()
