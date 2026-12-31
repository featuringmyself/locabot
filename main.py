from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from tools import volume_change, get_volume, increase_brightness, decrease_brightness, list_all_applications, open_application



agent = create_agent(
    model=ChatOllama(model="qwen3.5:0.8b", temperature = 0.5),
    tools=[volume_change, get_volume, increase_brightness, decrease_brightness, list_all_applications, open_application],
    # debug=True,
    system_prompt="You are a helpful assistant that can answer questions and help with tasks."
)

messages = {"messages": [{"role": "user", "content": "Open Calendar"}]}

response = agent.invoke(messages, config={"recursion_limit": 10})

print(response)