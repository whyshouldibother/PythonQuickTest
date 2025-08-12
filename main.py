from dotenv import load_dotenv
import os

import json

import requests


from selector import selector
load_dotenv()
apiKey = os.getenv("apiKey")

history = []
model = {
    "model": "openai/gpt-oss-120b",
    "temperature": 0.6,
    "max_completion_tokens": 4096,
    "top_p": 0.95,
    "stream": False,
    "reasoning_effort": "medium",
    "stop": "null",
}

def call(message: str):
    history.append({"role": "user", "content": message})
    url = f"https://api.groq.com/openai/v1/chat/completions"
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {apiKey}"}
    data = {
        "messages": history[-10:],
    }
    data.update(model)
    try:
        response = requests.post(url=url, headers=headers, json=data)
        reply = response.json()["choices"][0]["message"]
        history.append({"role": reply["role"], "content": reply["content"]})
        return reply["content"]
    except:
        return "Error"


envirnoment = {"envirnoment": "None"}


repl = True


def cmd_exit(*args):
    global repl
    repl = False


def cmd_clear(*args):
    history.clear()


def cmd_current(*args):
    for i in history[-10:]:
        print(f"{i['role']}:{i['content']}")


def cmd_history(*args):
    for i in history:
        print(f"{i['role']}:{i['content']}")

def cmd_select(*args):
    global model
    model = selector()

commands = {
    "exit": cmd_exit,
    "clear": cmd_clear,
    "current": cmd_current,
    "history": cmd_history,
    "select": cmd_select
}
while repl:
    prompt = str(input(">"))
    if prompt.startswith("!"):
        args = prompt[1:].split()
        cmd = args[0]

        commands.get(cmd, lambda: print(f"No command {cmd}"))(*args[1:])
    else:
        print(call(message=prompt))
