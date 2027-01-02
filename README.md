# Build an AI Agent in Python

### Another Boot.dev guided project

This program will be my third guided project using [Boot.dev](https://www.boot.dev)!
It's a small custom "toy" agent powered with rotating free models from the [OpenRouter API](https://openrouter.ai/).

---

## Setup Guide

1. Ensure both Git and Python 3.15.2 (via uv) are installed on your machine
2. Clone with `git clone https://github.com/jhecking-10/agent_py`
3. Create a free OpenRouter account and set up an API key
4. Create a `.env` file in the project root with the contents `OPENROUTER_API_KEY=<YOUR_API_KEY_HERE>`
5. Run with `uv run main.py [OPTIONS] "<YOUR_PROMPT_IN_QUOTES>"`
6. See available arguments with `--help`

**Important:** if you're using Windows, Smart App Control should be turned _off_

---

## Notes

The contents of the `calculator` directory were taken from Chapter 2, Lesson 1 of the aforementioned ["Build an AI Agent"](https://www.boot.dev/courses/build-ai-agent-python) project. None of the code in this folder is my own.

Very little code in this entire project was written by AI. The only lines not done manually were either taken from the lessons when offered or slightly refactored with the assistance of [Boots](https://www.boot.dev/blog/wiki/boots). Comprehension of nearly every line was considered vital during development.
