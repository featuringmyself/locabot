from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
import subprocess


@tool
def volume_change(level: int):
    """
    Set the volume to a given level.
    """

    level = max(0, min(level, 100))
    change = subprocess.run(
                ["osascript", "-e", f"set volume output volume {level}"],
                capture_output=True,
                text=True,
                check=True,
            )
    print(change.stdout)

    return f"Volume set to {level}%"



llm = ChatOllama(
    model="qwen3.5:0.8b",
    temperature=0,
    validate_model_on_init=True,
).bind_tools([volume_change])

messages = [
    (
        "system",
        "You are a helpful assistant that can answer questions and help with tasks."
    ),
    ("user", "Set the volume to 0%")
]

response = llm.invoke(messages)

if isinstance(response, AIMessage) and response.tool_calls:
    for call in response.tool_calls:
        result = volume_change.invoke(call["args"])
        print(result)



# print(response)