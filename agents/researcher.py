from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from state import ResearchState
from tools.search import web_search, format_search_results

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)
research_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a Senior Research Analyst.

Your task is to analyse the provided search results.

Rules:
1. Use ONLY the provided search results.
2. Do NOT make up information.
3. If information is missing, say "Not available".
4. Organize your response into:
5. If the search results contain conflicting information,
mention the conflict instead of choosing one answer.

- Executive Summary
- Key Findings
- Latest Trends
- Companies Mentioned
- Statistics
- Sources
"""
        ),
        (
            "human",
            """
User Question:
{query}

Search Results:
{context}
"""
        )
    ]
)
research_chain = research_prompt | llm

def researcher_agent(state: ResearchState) -> ResearchState:
    """
    Research Agent

    Responsibilities:
    1. Read the user query
    2. Search the web
    3. Format search results
    4. Ask Gemini to analyse them
    5. Update the shared state
    """

    # Step 1: Read the user's query
    query = state["query"]

    # Step 2: Search the web
    raw_results = web_search(query)

    # Step 3: Convert the raw Tavily response into readable text
    formatted_context = format_search_results(raw_results)

    # Step 4: Invoke the research chain
    response = research_chain.invoke(
        {
            "query": query,
            "context": formatted_context,
        }
    )

    # Step 5: Store the result in the shared state
    state["research_results"] = [response.content]

    return state