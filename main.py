import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key == None:
    raise RuntimeError("openrouter api key not found")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# create argument parser object to collect user input from cli
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

# call llm model to obtain response
response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
    temperature=0,
)

message = response.choices[0].message

if message.tool_calls:
    for tool_call in message.tool_calls:
        if tool_call.type == "function":
            result_message = call_function(tool_call)
            if not result_message["content"]:
                raise Exception(f"Empty result from {tool_call.function.name}")  # noqa: TRY002
            if args.verbose:
                print(f"-> {result_message['content']}")
else:
    print(f"{message.content}")


def main():
    if response.usage == None:
        raise RuntimeError("api request failed")

    if args.verbose:
        print(f"User prompt: {messages[0]['content']}")
        print(
            f"Prompt tokens: {response.usage.prompt_tokens}\nResponse tokens: {response.usage.completion_tokens}"
        )

    print(f"{response.choices[0].message.content}")


if __name__ == "__main__":
    main()
