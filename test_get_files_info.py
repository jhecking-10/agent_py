from functions.get_files_info import get_files_info


def main() -> None:
    test_cases: list[str] = [
        ".",
        "pkg",
        "/bin",
        "../",
    ]
    for case in test_cases:
        get_files_info("calculator", case)


if __name__ == "__main__":
    main()
