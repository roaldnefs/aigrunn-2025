# pip install -qU "langchain[ollama]" to call the model

from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain.agents.middleware import HumanInTheLoopMiddleware 
from langgraph.checkpoint.memory import InMemorySaver 
from langgraph.types import Command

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
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={"get_weather": True},
            description_prefix="Tool execution pending approval",
        )
    ],
    # Human-in-the-loop requires checkpointing to handle interrupts.
    # In production, use a persistent checkpointer like AsyncPostgresSaver.
    checkpointer=InMemorySaver(),
)

# Run the agent
inputs = {"messages": [{"role": "user", "content": "what is the weather in grunn"}]}
config = {"configurable": {"thread_id": "some_id"}} 

for event in agent.stream(inputs, stream_mode="values", config=config):
    if "messages" in event:
        event["messages"][-1].pretty_print()
    
    if "__interrupt__" in event:
        # Ask the human whether to approve or reject
        print("================================= Human Input ==================================")
        decision = input("Approve tool call? (y/n): ").strip().lower()
        decision_type = "approve" if decision == "y" else "reject"

        result = agent.invoke(
            Command(resume={"decisions": [{"type": decision_type}]}),
            config=config,
        )
        result["messages"][-1].pretty_print()