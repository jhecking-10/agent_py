import os
import subprocess

from openai.types import chat

schema_run_python_file: chat.ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a specifed Python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to Python file, relative to working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_dir: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute_path: str = os.path.abspath(working_dir)
        target_file: str = os.path.normpath(os.path.join(absolute_path, file_path))
        common_path: str = os.path.commonpath([absolute_path, target_file])
    except OSError as e:
        return f"    Error: {e.strerror}"

    if common_path != absolute_path:
        return f'    Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'    Error: "{file_path}" does not exist or is not a regular file'
    if not file_path.endswith(".py"):
        return f'    Error: "{file_path}" is not a Python file'

    command: list[str] = ["python", target_file]

    if args:
        for arg in args:
            command.extend(arg)
    try:
        agent_task: subprocess.CompletedProcess = subprocess.run(
            command,
            cwd=working_dir,
            capture_output=True,
            check=False,
            text=True,
            timeout=30.0,
        )
    except subprocess.SubprocessError as e:
        return f"    Error: executing Python file: {e}"

    exit_code: int = agent_task.returncode
    agent_output: str = f"STDOUT: {agent_task.stdout}\nSTDERR: {agent_task.stderr}"

    if exit_code != 0:
        agent_output += f"Process exited with code {exit_code}"
    if not agent_task.stdout and not agent_task.stderr:
        agent_output += "No output detected"
    return agent_output
