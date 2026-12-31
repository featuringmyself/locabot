from functools import lru_cache

from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain_ollama import ChatOllama
from tools import TOOLS
from router import choose_route

models = {
    "simple": ChatOllama(model="qwen3.5:0.8b", temperature=0.5),
    "medium": ChatOllama(model="gemma3:4b", temperature=0.5),
    "complex": ChatOllama(model="gemma3:12b", temperature=0.5),
    "uncensored": ChatOllama(model="huihui_ai/qwen3.5-abliterated:9b", temperature=0.5),
}
cached_route = lru_cache(maxsize=128)(choose_route)

@wrap_model_call
def laya_router(request, handler):
    last_user = next(m for m in reversed(request.messages) if m.type == "human")
    route = cached_route(last_user.text)
    return handler(request.override(model=models[route]))

agent = create_agent(
    model=models["simple"],  
    tools=TOOLS,
    middleware=[laya_router],
    system_prompt="You are a helpful assistant that can answer questions and help with tasks.",
)

history = []

while True:
    user_input = input("You: ")
    if user_input.lower() in {"exit", "quit"}:
        break

    history.append({"role": "user", "content": user_input})
    response = agent.invoke({"messages": history}, config={"recursion_limit": 10})
    history = response["messages"]
    print("AI:", history[-1].content)