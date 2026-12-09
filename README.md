# Basic AI Coding Agent
This is a basic AI agent that uses openrouter's api and free models. I made it to learn more about LLMs, the OpenAI SDK, and how they can be utilised.

### WARNING:
Please do not use this for anything serious, I made this just to get a better understanding of how agents work and there are definitely security problems I have not accounted for.

### Setup:
- git clone https://github.com/opendrill/python_ai_agent.git
- cd python_ai_agent
- python -m venv .venv
- source .venv/bin/activate
- pip install -r requirements.txt
- touch .env
- echo "API_KEY='paste your api key here'" > .env

### Using The Agent:
To view available arguments for the agent you can use the -h argument.
```bash
python3 main.py -h
```
Here is an example with no arguments, the agent loop can only run 20 times by default:
```bash
python3 main.py "Prompt goes here"
```
Here is an example with arguments, -v is for verbose, -i is for max loop iterations:
```bash
python3 main.py -v -i 20 "Prompt goes here"
```

### Guardrails:
- A working directory can be specified within call_function.py on line 28, the agent is restricted to working within this directory only. It cannot use the functions to interact with any directories or files outside of this directory.
- Python scripts the agent can run with functions/run_python_file.py have a timeout of 30 seconds.
- When overwriting files it will prompt for permission in the terminal.

### Example:
In this example I pointed the LLM at a Python calculator project with a bug (I did not write the calculator). I instructed the agent to fix the bug without giving it any information on what the bug was, it was able to find the file, read it, and rewrite it with the bug fixed. See evidence:
![ai-agent-proof](ai-agent-proof.png)
