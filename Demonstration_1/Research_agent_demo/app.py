import warnings
warnings.filterwarnings("ignore")

import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from langchain_tavily import TavilySearch
from langchain_experimental.tools import PythonREPLTool
from langchain.agents import create_agent

st.set_page_config(page_title="Research Assistant")
st.title("Research Assistant")
st.caption("Ask anything that needs current info and/or a calculation.")

question = st.text_input(
    "Your question:",
    placeholder="e.g. Find the current population of Japan and calculate 2% of it"
)

if st.button("Ask", type="primary") and question:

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

    with st.spinner("Searching and thinking..."):
        result = agent.invoke({"messages": [{"role": "user", "content": question}]})
        answer = result["messages"][-1].content

    st.markdown("### Answer")
    st.write(answer)