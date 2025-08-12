from dotenv import load_dotenv
import os

import json

import requests

load_dotenv()
apiKey = os.getenv("apiKey")

history = []
def call(message: str):
    history.append({'role':'user', 'content':message})
    url = f"https://api.groq.com/openai/v1/chat/completions"
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {apiKey}"}
    data = {
        "model": "openai/gpt-oss-120b",
        "messages": history,
        "temperature": 0.6,
        "max_completion_tokens": 4096,
        "top_p": 0.95,
        "stream": False,
        "reasoning_effort": "medium",
        "stop": "null",
    }
    try:
        response = requests.post(url=url, headers=headers, json=data)
        reply = response.json()['choices'][0]['message']
        history.append({'role':reply['role'], 'content':reply['content']})
        return reply['content']
    except:
        return "Error"

while True:
    prompt = str(input(">"))
    if(prompt[0]=='!'):
        command = prompt.split(' ')[0][1:]
        if(command == 'exit'):
            break
    else: print(call(prompt))