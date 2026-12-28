import sys

sys.path.append("../agent_py")

try:
    from functions.get_files_info import get_files_info

    def main() -> None:
        test_cases: list[str] = [
            "calculator",
            "pkg",
            "/bin",
            "../",
        ]

        for case in test_cases:
            get_files_info(".", case)

    if __name__ == "__main__":
        main()

except ModuleNotFoundError as e:
    print(f"Failure: {e} in current directory")
