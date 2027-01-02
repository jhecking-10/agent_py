# Build an AI Agent in Python

### Another Boot.dev guided project

This program will be my third guided project using [Boot.dev](https://www.boot.dev)!
It's a small custom "toy" agent powered with free models from the [OpenRouter API](https://openrouter.ai/).

---

## Setup Guide

1. Ensure both Git and Python 3.15.2 (via uv) are installed on your machine
2. Clone with `git clone https://github.com/jhecking-10/agent_py`
3. Create an OpenRouter account and set up an API key
4. Create a `.env` file in the project root with the contents `OPENROUTER_API_KEY=yourapikeyhere`
5. Run with `uv run main.py "prompt in quotes"`
6. See available flags with `-h`

Note: on Windows, Smart App Control should be turned _off_

---

Note: the contents of the `calculator` directory were taken from Chapter 2, Lesson 1 of the aforementioned ["Build an AI Agent"](https://www.boot.dev/courses/build-ai-agent-python) project.
None of the code in this folder is my own.
