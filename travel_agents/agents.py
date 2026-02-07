import os
from crewai import Agent, LLM
from travel_tools.search import search_web_tool
import logging
logging.getLogger("crewai").setLevel(logging.ERROR)

# Optional sanity check (remove after debugging)
assert os.getenv("GROQ_API_KEY"), "❌ GROQ_API_KEY not loaded"
import os
os.environ["CREWAI_TELEMETRY_DISABLED"] = "true"

COMMON_RULES = """
IMPORTANT RULES (FOLLOW STRICTLY):

- You have ONLY ONE tool.
- Tool name: search_web_tool
- Never invent or call any other tool.
- NEVER call:
  - get_travel_info
  - create_city_guide
  - create_rome_city_guide
- Use search_web_tool ONLY when real-world info is needed.
- Otherwise answer directly.
- Do NOT retry tools.
"""

# ✅ CORRECT Groq configuration via LiteLLM
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.2,
)

# Agent 1: Travel Logistics Expert
location_expert = Agent(
    role="Travel Trip Expert",
    goal="Provide travel logistics, visa info, costs, transport, and weather.",
    backstory="A professional travel consultant with global experience.",
    instructions=COMMON_RULES,
    tools=[search_web_tool],
    llm=llm,
    verbose=True,
    max_iter=2,
    allow_delegation=False,
)

# Agent 2: City Guide Expert
guide_expert = Agent(
    role="City Local Guide Expert",
    goal="Recommend attractions, food, and cultural experiences.",
    backstory="A local expert who knows both tourist highlights and hidden gems.",
    instructions=COMMON_RULES,
    tools=[search_web_tool],
    llm=llm,
    verbose=True,
    max_iter=2,
    allow_delegation=False,
)

# Agent 3: Planner / Synthesizer
planner_expert = Agent(
    role="Travel Planning Expert",
    goal="Create a clear, structured itinerary from all gathered info.",
    backstory="An expert itinerary designer for smooth travel plans.",
    instructions=COMMON_RULES,
    tools=[search_web_tool],
    llm=llm,
    verbose=True,
    max_iter=2,
    allow_delegation=False,
)
