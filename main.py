from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langchain.agents import create_agent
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


@tool
def get_volume():
    """
    Get the current volume of the computer.
    """
    volume = subprocess.run(
        ["osascript", "-e", "output volume of (get volume settings)"],
        capture_output=True,
        text=True,
        check=True,
    )
    return volume.stdout


agent = create_agent(
    model=ChatOllama(model="qwen3.5:0.8b", temperature = 0.5),
    tools=[volume_change, get_volume],
    debug=True,
    system_prompt="You are a helpful assistant that can answer questions and help with tasks."
)

messages = {"messages": [{"role": "user", "content": "Turn the volume down a bit"}]}

response = agent.invoke(messages, config={"recursion_limit": 10})

# print(response)