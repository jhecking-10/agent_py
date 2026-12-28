import sys

sys.path.append("../agent_py")

try:
    from functions.get_file_content import get_file_content

    def main() -> None:
        test_cases: list[str] = [
            "config.py",
            "calculator/pkg/render.py",
            "/bin/cat",
            "pkg/does_not_exist.py",
        ]

        for case in test_cases:
            print(get_file_content(".", case))

    if __name__ == "__main__":
        main()

except ModuleNotFoundError as e:
    print(f"Failure: {e} in current directory")
