from langchain.agents import create_agent, structured_output
from langchain_ollama import ChatOllama
from tools import TOOLS


agent = create_agent(
    model=ChatOllama(model="qwen3.5:0.8b", temperature = 0.5),
    tools=TOOLS,
    # debug=True,
    system_prompt="You are a helpful assistant that can answer questions and help with tasks.",
)

history = []

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        break

    history.append({"role": "user", "content": user_input})
    # messages = {"messages": [{"role": "user", "content": "How much juice is left in the battery?"}]}

    response = agent.invoke({"messages": history}, config={"recursion_limit": 10})

    history = response["messages"]
    # print("Response: ", response)
    # print("--------------------------------")
    # print("History: ", history)
    print("AI: ", history[-1].content)