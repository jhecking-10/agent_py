import sys

sys.path.append("../agent_py")

try:
    from functions.run_python_file import run_python_file

    def main() -> None:
        test_cases: list[str] = [
            "tests.py",
            "../main.py",
            "nonexistent.py",
            "lorem.txt",
            "scratch.py",
        ]

        for case in test_cases:
            print(run_python_file(".", case))

    if __name__ == "__main__":
        main()

except ModuleNotFoundError as e:
    print(f"Failure: {e} in current directory")
