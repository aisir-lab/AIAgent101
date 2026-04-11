# ============================================================
# Exercise 01 — Hello, Agent!
# Building AI Agents Workshop — Beginner Level
#
# Goal:    Build your first ReAct reasoning agent and watch
#          it think step-by-step using Ollama (LLaMA 3).
# Tools:   calculator, get_current_year
# Run:     python exercise_01_hello_agent.py
# ============================================================

from langchain_ollama import ChatOllama
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools import tool
from langchain import hub


# ── 1. Define tools the agent can use ───────────────────────
# The @tool decorator turns a regular Python function into
# a tool the agent can choose to call during reasoning.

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


# ── 2. Create the LLM (runs locally via Ollama) ─────────────
# temperature=0 makes the model more deterministic (less random),
# which helps the agent follow the ReAct format reliably.
llm = ChatOllama(model="phi", temperature=0)


# ── 3. Load a pre-built ReAct prompt template ───────────────
# This prompt tells the LLM how to format its Thought / Action /
# Observation reasoning steps. It's hosted on LangChain Hub.
# prompt = hub.pull("hwchase17/react")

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

Question: What is 2 + 2?
Thought: I need to calculate 2 + 2 using the calculator tool.
Action: calculator
Action Input: 2 + 2
Observation: 4
Thought: I now know the final answer.
Final Answer: 4

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)


# ── 4. Create the agent ─────────────────────────────────────
tools = [calculator, get_current_year]
agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)


# ── 5. Wrap in an executor (handles the reasoning loop) ─────
# verbose=True prints the agent's internal thoughts to the console.
# handle_parsing_errors=True lets the agent recover from format mistakes.
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=10,
)


# ── 6. Run the agent ────────────────────────────────────────
print("\n" + "=" * 60)
print("Exercise 01 — Hello, Agent!")
print("=" * 60)

questions = [
    "What is 1234 * 5678? Also, what year is it?",
    # Uncomment to try more questions:
    # "If I have 17 apples and give away 6, then double what remains, how many do I have?",
    # "What is (100 * 3.14159) / 7? Round to 2 decimal places.",
    # "What year is it, and what will the year be in 10 years?",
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
#   my_question = "What is 999 * 999?"
#   result = agent_executor.invoke({"input": my_question})
#   print(result["output"])
