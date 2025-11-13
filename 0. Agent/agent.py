# pip install -qU "langchain[ollama]" to call the model

from langchain.agents import create_agent
from langchain_ollama import ChatOllama

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always rainy in {city}!"

llm = ChatOllama(
    model="gpt-oss:20b",
)

agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="You are a helpful assistant. Use tools. Give the weather in a joke.",
)

# Run the agent
inputs = {"messages": [{"role": "user", "content": "what is the weather in grunn"}]}
for event in agent.stream(inputs, stream_mode="values"):
    if "messages" in event:
        event["messages"][-1].pretty_print()