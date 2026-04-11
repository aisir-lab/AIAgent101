# ============================================================
# Exercise 02 — Data Analyst Agent
# Building AI Agents Workshop — Beginner Level
#
# Goal:    Give the agent a CSV dataset. It writes Python /
#          pandas code, runs it, reads the output, and explains
#          results in plain English — correcting its own errors.
# Dataset: titanic.csv  (switch to iris.csv to explore more)
# Tools:   PythonAstREPLTool
# Run:     python exercise_02_data_analyst.py
#
# NOTE: Install extra dependency if needed:
#       pip install langchain-experimental
# ============================================================

import pandas as pd
from langchain_ollama import ChatOllama
from langchain_experimental.tools import PythonAstREPLTool
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub


# ── 1. Load the dataset ─────────────────────────────────────
# The DataFrame is loaded here and passed into the agent's
# Python environment so it can write code against it.
df = pd.read_csv("data/titanic.csv")

print(f"Dataset loaded: {len(df)} rows, {len(df.columns)} columns")
print(f"Columns: {list(df.columns)}\n")


# ── 2. Create the Python REPL tool ──────────────────────────
# PythonAstREPLTool lets the agent write and EXECUTE Python code.
# We inject the DataFrame `df` into the tool's local namespace
# so the agent can reference it directly in its code.
python_repl = PythonAstREPLTool(locals={"df": df})


# ── 3. Set up the LLM ───────────────────────────────────────
llm = ChatOllama(model="phi", temperature=0)
prompt = hub.pull("hwchase17/react")


# ── 4. Build the agent ──────────────────────────────────────
tools = [python_repl]
agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=15,   # Allow multiple code-fix attempts
)


# ── 5. Ask a data analysis question ─────────────────────────
# The agent will write pandas code, run it, see the output,
# and continue reasoning until it can answer fully.

question = """
The variable `df` contains Titanic passenger data with these columns:
Survived (0=No, 1=Yes), Pclass (1/2/3), Name, Sex, Age, SibSp, Parch, Fare, Embarked.

Please answer ALL of the following using pandas:
1. What was the overall survival rate (as a percentage)?
2. Which passenger class (1, 2, or 3) had the highest survival rate?
3. What was the average age of survivors vs non-survivors?
4. Did more males or females survive? Show the counts.

Write the code, run it, then summarise the findings clearly in plain English.
"""

# ── Titanic Questions to Try ─────────────────────────────────
# Uncomment any question below and replace `question` above:
#
# question = "Using df (Titanic data), find the top 5 most expensive fares paid and
#             show the passenger name, class, and whether they survived."
#
# question = "Using df (Titanic data), what percentage of children under 10 survived?
#             How does that compare to the overall survival rate?"
#
# question = "Using df (Titanic data), group passengers by embarkation port (Embarked)
#             and show the average fare and survival rate for each port."


# ── Iris Dataset Alternative ─────────────────────────────────
# Switch to iris.csv and try:
#
# df = pd.read_csv("iris.csv")
# question = """
# The variable `df` contains the Iris flower dataset with columns:
# sepal_length, sepal_width, petal_length, petal_width, species.
# Answer: What are the mean petal length and petal width for each species?
# Which species has the largest average petal area (length x width)?
# """


# ── 6. Run the agent ────────────────────────────────────────
print("=" * 60)
print("Exercise 02 — Data Analyst Agent")
print("=" * 60)
print(f"\nQuestion:\n{question.strip()}\n")

result = agent_executor.invoke({"input": question})

print("\n" + "=" * 60)
print("=== Final Analysis Report ===")
print("=" * 60)
print(result["output"])


# ── What to Notice ───────────────────────────────────────────
# Watch the terminal carefully. If the agent writes incorrect code
# (e.g., wrong column name), it will see the error from the REPL
# tool, then automatically fix and retry. This self-correction
# loop is a key feature of agentic behavior!
