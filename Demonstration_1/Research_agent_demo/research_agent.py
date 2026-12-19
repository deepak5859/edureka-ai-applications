from dotenv import load_dotenv
load_dotenv()

from langchain_tavily import TavilySearch
from langchain_experimental.tools import PythonREPLTool
from langchain.agents import create_agent


search_tool = TavilySearch(max_results=5, topic="general")
code_tool = PythonREPLTool()
tools = [search_tool, code_tool]


agent = create_agent(
    model="openrouter:anthropic/claude-sonnet-4.5",
    tools=tools,
    system_prompt=(
        "You are a research assistant. Use web search to find current "
        "information, and use the code tool to perform any calculations "
        "or data processing needed to answer the question."
    ),
)

print("Research Assistant (type 'quit' to exit)\n")

while True:
    question = input("Ask a question: ").strip()

    if question.lower() in ("quit", "exit"):
        print("Goodbye!")
        break

    if not question:
        continue

    print("\nWorking on it...\n")

    result = agent.invoke({"messages": [{"role": "user", "content": question}]})

    print("="*60)
    print("FINAL ANSWER")
    print("="*60)
    print(result["messages"][-1].content)
    print("="*60 + "\n")