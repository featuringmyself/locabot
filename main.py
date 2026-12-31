from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from tools import volume_change, get_volume



agent = create_agent(
    model=ChatOllama(model="qwen3.5:0.8b", temperature = 0.5),
    tools=[volume_change, get_volume],
    debug=True,
    system_prompt="You are a helpful assistant that can answer questions and help with tasks."
)

messages = {"messages": [{"role": "user", "content": "Turn the volume down a bit"}]}

response = agent.invoke(messages, config={"recursion_limit": 10})

# print(response)