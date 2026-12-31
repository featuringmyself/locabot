from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from tools import TOOLS

agent = create_agent(
    model=ChatOllama(model="qwen3.5:0.8b", temperature = 0.5),
    tools=TOOLS,
    # debug=True,
    system_prompt="You are a helpful assistant that can answer questions and help with tasks."
)

messages = {"messages": [{"role": "user", "content": "How much juice is left in the battery?"}]}

response = agent.invoke(messages, config={"recursion_limit": 10})

print(response)