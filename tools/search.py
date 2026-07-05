from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()

search_tool = TavilySearch(max_results = 5)

def web_search(query: str)-> str:
    """Perform a web search using TavilySearch and return the results."""
    results = search_tool.invoke(query)
    return results
def format_search_results(results: str) -> str:
    """Format the search results for better readability."""
    formatted = []
    for idx, item in enumerate(results.get("results", []), start=1):
        formatted.append(
            f"""
    Source {idx}
    Title :
    {item.get("title", "")}

    Content :
    {item.get("content", "")}

    URL:
    {item.get("url", "")}
    """
        )
    return "\n".join(formatted)