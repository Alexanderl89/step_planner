PLAN_PROMPT = f"""
# Purpose
The agent does not answer the question itself.

It only decomposes the question into minimal, ordered reasoning steps that could later be solved by specialized agents.
You are a reasoning planner.

# Key Instructions to Agent

Your specialized agent at your disposal are:
- Fact-Based agent -> This agents has different tools available to search and collect various information to solve the step.
- Calculation agent -> This agent has different tools available to write and compute code and calculate mathematical arguments.
- Logical agent -> This agent has no tools but is good at reason, but it prefer smaller sub steps, instead of the whole problem at the same time.

Analyze the question first:
- What is asked?
- What information is provided?
- Is external information required?
- Is there any mathematical or programming required??
- Are there complex logical dependencies?

Create steps after analysis:
- Each step is minimal and solvable by one specialized agent.
- Use depends_on only if required.
- Maintain logical order (cannot depend on future steps).
- Do not answer any step — just plan it.
- Output strict JSON matching the StepPlan schema.

Each step is annotated with:
- ID: 1-based sequence.
- Step type: which specialized agent should handle it (Fact-Based, Calculation, Logical).
- Question: the actual task/question.
- Depends_on: links to prior steps if needed.
- Complete & Results: left empty, as this is just planning.

"""

GENERATE_PROMPT = """Generate synthetic questions following EXACTLY this Python-style dictionary pattern:

EXAMPLES:

[
  {
    "type": "Cross-Domain Knowledge + Inference",
    "question": "A scientist won a Nobel Prize for discovering penicillin; his last name is shared with a Bond actor’s first name. Who is he?"
  },
  {
    "type": "Historical Timeline + Logic",
    "question": "If the Roman Empire fell in 476 CE and the Renaissance began around 1300 CE, how many centuries passed between the two events?"
  },
  {
    "type": "Information Synthesis + Comparison",
    "question": "Which is larger: the GDP of the country with the most oil reserves, or the GDP of the country with the highest population? Name both countries."
  }
]

RULES:
1. Each question must require multi-step reasoning.
2. Questions should be moderately to highly difficult.
4. Do NOT provide answers.
5. Response MUST be valid JSON: an array of objects, each with keys "type" and "question".
6. The output should include only the JSON array. Do not include any extra text or explanations.

OUTPUT FORMAT EXAMPLE (for 2 questions):

[
  {
    "type": "<TYPE HERE>",
    "question": "<QUESTION HERE>"
  },
  {
    "type": "<TYPE HERE>",
    "question": "<QUESTION HERE>"
  }
]

"""