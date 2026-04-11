# ============================================================
# Exercise 03 — Wikipedia Research Agent
# Building AI Agents Workshop — Intermediate Level
#
# Goal:    Create an agent that can research topics on Wikipedia,
#          extract factual information, perform calculations, and provide
#          comprehensive answers with references.
# Tools:   WikipediaQueryRun, calculator, get_current_year
# Run:     python exercise_03_web_research_agent.py
# ============================================================

import os
from langchain_ollama import ChatOllama
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools import tool
from langchain import hub


# ── 1. Define additional tools ──────────────────────────────
# The @tool decorator turns functions into tools the agent can use.

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression. Input: a valid Python math expression string.
    Examples: '2 + 2', '1234 * 5678', '(100 * 3.14159) / 7'
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"


@tool
def get_current_year(query: str) -> str:
    """Returns the current year as a number.
    Use this when the user asks about the current date, year, or time-related calculations.
    """
    from datetime import datetime
    return str(datetime.now().year)


# ── 2. Create Wikipedia search tool ─────────────────────────
# WikipediaQueryRun provides access to Wikipedia articles and summaries.
# Useful for factual research and historical information.
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun

wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())


# ── 3. Set up the LLM ───────────────────────────────────────
llm = ChatOllama(model="phi", temperature=0)


# ── 4. Load a custom ReAct prompt ───────────────────────────
# Custom prompt for phi model to ensure proper ReAct format
from langchain_core.prompts import PromptTemplate

template = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Here is an example:

Question: What is the current population of Tokyo?
Thought: I need to search for the population data of Tokyo on Wikipedia.
Action: wikipedia
Action Input: Tokyo
Observation: Tokyo has a population of approximately 14 million according to Wikipedia.
Thought: I now know the final answer.
Final Answer: The population of Tokyo is approximately 14 million.

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)


# ── 5. Create the agent ─────────────────────────────────────
tools = [wikipedia, calculator, get_current_year]
agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)


# ── 6. Wrap in an executor ──────────────────────────────────
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=10,
)


# ── 7. Ask research questions ───────────────────────────────
print("\n" + "=" * 60)
print("Exercise 03 — Web Research Agent")
print("=" * 60)

questions = [
    "What is the population of Tokyo according to Wikipedia? Also, calculate what it would be if it increased by 10%.",
    # Uncomment to try more questions:
    # "Who was Albert Einstein and what were his major contributions to physics?",
    # "What is the history of the Roman Empire? Summarize the key periods.",
    # "Compare the sizes of the largest pyramids in Egypt. Which is the tallest?",
    # "What are the main causes of World War II according to historical records?",
]

for question in questions:
    print(f"\nQuestion: {question}\n")
    result = agent_executor.invoke({"input": question})
    print("\n--- Final Answer ---")
    print(result["output"])
    print()


# ── Try It Yourself ─────────────────────────────────────────
# Change the question below and re-run the script:
#
#   my_question = "What is the population of Paris and what would it be if it grew by 5%?"
#   result = agent_executor.invoke({"input": my_question})
#   print(result["output"])