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


def main():
    print("Hello from agent-py!")
    response = generate_response(create_client(get_api()))
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
