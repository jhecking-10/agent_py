from functions.get_file_content import get_file_content


def main() -> None:
    test_cases: list[str] = [
        "main.py",
        "pkg/calculator.py",
        "/bin/cat",
        "pkg/does_not_exist.py",
    ]
    for case in test_cases:
        print(get_file_content("calculator", case))


if __name__ == "__main__":
    main()
