
from dotenv import load_dotenv
import os

import requests
load_dotenv()
apiKey = os.getenv("apiKey")

def call(message: str, history: list[dict], model: dict):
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