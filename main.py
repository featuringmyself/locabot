from langchain_core.tools import tool
from langchain_ollama import ChatOllama
import subprocess


@tool
def volume_change(level: int):
    """
    Set the volume to a given level.
    """

    level = max(0, min(level, 100))
    subprocess.run(["osascript", f"set volume output volume {level}"], check=True)

    return f"Volume set to {level}%"



llm = ChatOllama(
    model="gemma3:4b",
    temperature=0
)

messages = [
    (
        "system",
        "You are a helpful assistant that can answer questions and help with tasks."
    ),
    ("user", "Set the volume to 50%")
]

response = llm.invoke(messages)

print(response)