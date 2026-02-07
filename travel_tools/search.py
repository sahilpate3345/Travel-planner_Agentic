from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchResults

@tool("search_web_tool")
def search_web_tool(query: str) -> str:
    """
    ONLY web search tool available.
    Use this tool only when real-world or current information is required.
    """
    search = DuckDuckGoSearchResults(num_results=5)
    return search.run(query)
