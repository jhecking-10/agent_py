import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat.chat_completion import ChatCompletion
from openai.types.completion_usage import CompletionUsage


def get_parsed_args() -> argparse.Namespace:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument(
        "user_prompt",
        type=str,
        help="enter a prompt in quotation marks",
    )
    args: argparse.Namespace = parser.parse_args()
    return args


def get_api() -> str:
    load_dotenv()  # loads environment variables from .env
    api_key: str | None = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("API key not found")
    return api_key


def create_client(key: str) -> OpenAI:
    client: OpenAI = OpenAI(  # class imported from openai library
        base_url="https://openrouter.ai/api/v1",
        api_key=key,
    )
    return client


def generate_response(client: OpenAI, user_prompt: str) -> ChatCompletion:
    response: ChatCompletion = client.chat.completions.create(
        model="openrouter/free",  # model ID
        messages=[  # list of message objects
            {
                "role": "user",
                "content": user_prompt,
            }
        ],
    )
    return response  # chat completion object


def get_tokens(response: ChatCompletion) -> dict[str, int]:
    usage: CompletionUsage | None = response.usage
    tokens: dict[str, int] = {}
    if usage is None:
        raise RuntimeError("No response usage property. Possible failed API request")
    tokens["prompt_tokens"] = usage.prompt_tokens
    tokens["response_tokens"] = usage.completion_tokens
    return tokens


def get_message_content(response: ChatCompletion) -> str:
    if not response.choices:
        raise RuntimeError("No choices in response. Possible failed API request")
    content: str | None = response.choices[0].message.content
    if content is None:
        raise RuntimeError("Response has no message content")
    return content


def main() -> None:
    print("Hello from agent_py!")
    user_prompt: str = get_parsed_args().user_prompt
    key: str = get_api()
    client: OpenAI = create_client(key)
    response: ChatCompletion = generate_response(client, user_prompt)
    message_content: str = get_message_content(response)
    tokens: dict[str, int] = get_tokens(response)
    print(
        f"Prompt tokens: {tokens['prompt_tokens']}\nResponse tokens: {tokens['response_tokens']}"
    )
    print(f"Response:\n{message_content}")


if __name__ == "__main__":
    main()
