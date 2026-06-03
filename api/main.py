from fastapi import FastAPI
from ollama import Client
import json
import traceback

client = Client(
    host="http://ollama-service:11434"
)

app = FastAPI(
    title="AI DevOps Assistant",
    version="1.0"
)

with open("commands.json") as f:
    commands = json.load(f)


@app.get("/")
def home():
    return {
        "message": "AI DevOps Assistant"
    }


@app.get("/query/{topic}")
def query(topic: str):

    return commands.get(
        topic.lower(),
        {
            "error": "Topic not found"
        }
    )


@app.get("/ask/{topic}")
def ask(topic: str):

    try:

        cmd = commands.get(topic.lower())

        if not cmd:
            return {
                "error": "Topic not found"
            }

        prompt = f"""
You are a Linux DevOps assistant.

Command:
{cmd['command']}

Description:
{cmd['description']}

Explain:

1. What it does
2. When to use it
3. Give an example
"""

        response = client.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return {
            "command": cmd["command"],
            "description": cmd["description"],
            "answer": response.message.content
        }

    except Exception as e:

        traceback.print_exc()

        return {
            "error": str(e)
        }
