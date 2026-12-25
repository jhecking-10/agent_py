from functions.run_python_file import run_python_file


def main() -> None:
    test_cases: list[str] = [
        "main.py",
        "tests.py",
        "../main.py",
        "nonexistent.py",
        "lorem.txt",
    ]
    for case in test_cases:
        print(run_python_file("calculator", case))
    print(run_python_file("calculator", "main.py", ["3 + 5"]))


if __name__ == "__main__":
    main()
