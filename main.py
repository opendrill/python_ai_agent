import os
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
import argparse

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("-v", "--verbose", dest="verbose", action="store_true", help="Enable verbose mode")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("API_KEY")
if api_key == None:
    raise RuntimeError("Openrouter API key not found.")

messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": args.user_prompt
    },
]

#The client to use. Openrouter uses OpenAI's SDK.
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

#LLM's response 
response = client.chat.completions.create(
    #The LLM model to query.
    model="openrouter/free",
    #Messages to send, list of dicts.
    messages=messages, 
    #lower the temp, the more deterministic the output will be.
    temperature=0,
    )

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
print(f"Response: {response.choices[0].message.content}")
