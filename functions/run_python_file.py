import os
import subprocess
import sys

sys.path.append("../agent_py")

from openai.types import chat

from validate_path import validate_path

schema_run_python_file: chat.ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a function from a specifed Python file",
        "parameters": {
            "type": "object",
            "properties": {
                "target_file": {
                    "type": "string",
                    "description": "Path to Python file (relative to working directory)",
                },
            },
            "required": ["target_file"],
        },
    },
}


def run_python_file(
    working_directory: str, target_file: str, args: list[str] | None = None
) -> str:
    try:
        file_path: str = validate_path(working_directory, target_file)
    except ValueError as e:
        return f"Error: {e}"

    if not os.path.isfile(file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command: list[str] = ["python", file_path]

    if args:
        for arg in args:
            command.extend(arg)
    try:
        agent_task: subprocess.CompletedProcess = subprocess.run(
            command,
            cwd=working_directory,
            capture_output=True,
            check=False,
            text=True,
            timeout=30.0,
        )
    except subprocess.SubprocessError as e:
        return f"Error: problem executing Python file: {e}"

    exit_code: int = agent_task.returncode
    agent_output: str = f"STDOUT: {agent_task.stdout}\nSTDERR: {agent_task.stderr}"

    if exit_code != 0:
        agent_output += f"\nError: Process exited with code {exit_code}"
    if not agent_task.stdout and not agent_task.stderr:
        agent_output += "\nError: No output detected"
    return agent_output
