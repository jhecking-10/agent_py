import sys

sys.path.append("../agent_py")

try:
    from functions.write_file import write_file

    def main() -> None:
        test_cases: dict[str, str] = {
            "test.txt": "this is a test text file",
            "test.md": "this is a test markdown file",
            "test.log": "this is a test log file",
        }

        for case in test_cases.items():
            write_file(".", case[0], case[1])

    if __name__ == "__main__":
        main()
        print("Success")

except ModuleNotFoundError as e:
    print(f"Failure: {e} in current directory")
