import argparse
import json
import sys
import os

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import call_function

#Capabilities
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

available_functions = [
    schema_get_file_content,
    schema_get_files_info,
    schema_run_python_file,
    schema_write_file,
]

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("-v", "--verbose", dest="verbose", action="store_true", help="Enable verbose mode")
parser.add_argument("-i", "--iterations", type=int, dest="iterations", default=20, help="Maximum number of times a model can iterate through responses, default=20")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("API_KEY")
if api_key == None:
    raise RuntimeError("API key not found.")

#The client to use. Openrouter uses OpenAI's SDK.
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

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

for m in range(args.iterations):
    #LLM's response
    try: 
        response = client.chat.completions.create(
            #The LLM model to query.
            model="openrouter/free",
            #Messages to send, list of dicts.
            messages=messages, 
            #lower the temp, the more deterministic the output will be.
            temperature=0,
            #functions the llm can use.
            tools=available_functions,
            )
    except Exception as e:
        print(f"Request failed: {e}")
        sys.exit(1)

    if response.choices[0].finish_reason == "length":
        print("Ran out of tokens.")
        sys.exit(1)

    message = response.choices[0].message
    messages.append(message)
    
    #Either runs a function or outputs a response.
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if not result_message["content"]:
                raise Exception("No content returned.")
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)
    else:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        print(f"Response: {message.content}")
        break
else: #if the for loop breaks:
    print(f"Agent hit max iterations value: {args.iterations}")
    sys.exit(1) #1 for error 0 for success