from functions.get_files_info import validate_path


def main() -> None:
    test_cases: list[str] = [
        ".",
        "/bin",
        "../",
        "main.py",
        "",
        "get_files_info.py",
        "pkg",
    ]
    for case in test_cases:
        print(validate_path("calculator", case))


if __name__ == "__main__":
    main()
