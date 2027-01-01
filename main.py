import argparse
import json
import os
import platform

from dotenv import load_dotenv
from openai import OpenAI
from openai.types import chat, completion_usage

from call_function import available_functions, call_function
from prompts import system_prompt


def get_parsed_args() -> argparse.Namespace:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument(
        "user_prompt",
        type=str,
        help="enter a prompt in quotation marks",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="enables verbose output"
    )
    parser.add_argument(
        "-V", "--version", action="store_true", help="prints current program version"
    )
    args: argparse.Namespace = parser.parse_args()
    return args


def get_api() -> str:
    load_dotenv()  # loads environment variables from .env
    api_key: str | None = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("Error: API key not found")
    return api_key


def create_client(key: str) -> OpenAI:
    client: OpenAI = OpenAI(  # class imported from openai library
        base_url="https://openrouter.ai/api/v1",
        api_key=key,
    )
    return client


def generate_response(client: OpenAI, user_prompt: str) -> chat.ChatCompletion:
    messages: list[chat.ChatCompletionMessageParam] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    response: chat.ChatCompletion = client.chat.completions.create(
        model="openrouter/free",  # model ID
        tools=available_functions,
        messages=messages,  # list of message objects
        temperature=0,
    )
    return response  # chat completion object


def get_tokens(response: chat.ChatCompletion) -> dict[str, int]:
    usage: completion_usage.CompletionUsage | None = response.usage
    if usage is None:
        raise RuntimeError(
            "Error: No response usage property. Possible failed API request"
        )
    return {
        "prompt_tokens": usage.prompt_tokens,
        "response_tokens": usage.completion_tokens,
    }


def get_message_content(response: chat.ChatCompletion) -> None:
    if not response.choices:
        raise RuntimeError("Error: No choices in response. Possible failed API request")

    try:
        message: chat.ChatCompletionMessage = response.choices[0].message
        content: str | None = message.content
        calls: list[chat.ChatCompletionMessageToolCallUnion] | None = message.tool_calls
        args: argparse.Namespace = get_parsed_args()

        if calls:
            for call in calls:
                if call.type == "function":
                    func_args: dict[str, str] = json.loads(
                        call.function.arguments or "{}"
                    )
                    if args.verbose:
                        print(f"Calling function: {call.function.name}({func_args})")

                    result_message: dict | None = call_function(call)

                    if result_message and not result_message["content"]:
                        print("Notice: Result message has no content")

                    print(result_message)
        elif message.content:
            print(f"LLM response:\n{content}")
        else:
            raise RuntimeError(
                "Error: Response has no message content and/or LLM failed to call a tool"
            )
    except RuntimeError as e:
        print(f"    {e}")


def main() -> None:
    args: argparse.Namespace = get_parsed_args()
    user_prompt: str = get_parsed_args().user_prompt
    key: str = get_api()
    client: OpenAI = create_client(key)
    response: chat.ChatCompletion = generate_response(client, user_prompt)
    tokens: dict[str, int] = get_tokens(response)
    if args.version:
        print(  # hard-coding project version temporarily
            f"Running agent_py 0.1.0 using Python {platform.python_version()}"
        )
    if args.verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {tokens['prompt_tokens']}")
        print(f"Response tokens: {tokens['response_tokens']}")
    get_message_content(response)


if __name__ == "__main__":
    main()
