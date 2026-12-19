from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver


model= ChatGroq(model="openai/gpt-oss-120b")
search = GoogleSerperAPIWrapper()

agent = create_agent(
  model=model,
  tools=[search.run],
  checkpointer=MemorySaver(),
  system_prompt="You are an agent and can search for any question on google"
  
)


while True:
  query= input("user: ")
  if query.lower() in ["quit","bye","exit"]:
    print("Good Bye")
    break

  response = agent.invoke(
    {"messages":[{"role":"user","content":query}]},
    {"configurable":{"thread_id":"1"}},
    )  
  print("AI:", response["messages"][-1].content)

