from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma3:4b",
    temperature=0
)

messages = [
    (
        "system",
        "You are a helpful assistant that can answer questions and help with tasks."
    ),
    ("user", "HIII")
]

response = llm.invoke(messages)

print(response)