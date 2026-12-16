import os

from dotenv import load_dotenv
from openai import OpenAI


def get_api():
    load_dotenv()  # loads environment variables from .env
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("API key not found")
    return api_key


def create_client(key):
    client = OpenAI(  # class imported from openai library
        base_url="https://openrouter.ai/api/v1",
        api_key=key,
    )
    return client


def generate_response(client):
    response = client.chat.completions.create(
        model="openrouter/free",  # model ID
        messages=[  # list of message objects
            {
                "role": "user",
                "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
            }
        ],
    )
    return response  # chat completion object


def get_tokens(response):
    tokens = {}
    if hasattr(response, "usage"):
        tokens["prompt_tokens"] = response.usage.prompt_tokens
        tokens["response_tokens"] = response.usage.completion_tokens
    else:
        raise RuntimeError("No response usage property. Possible failed API request")
    return tokens


def main():
    print("Hello from agent-py!")
    key = get_api()
    client = create_client(key)
    response = generate_response(client)
    tokens = get_tokens(response)
    print(
        f"Prompt tokens: {tokens['prompt_tokens']}\nResponse tokens: {tokens['response_tokens']}"
    )
    print(f"Response:\n{response.choices[0].message.content}")


if __name__ == "__main__":
    main()
