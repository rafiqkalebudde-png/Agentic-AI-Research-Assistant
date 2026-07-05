from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from state import ResearchState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

planner_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert Research Planner.

Your ONLY responsibility is to create a research plan.

Do NOT answer the user's question.

Return exactly 5 concise research steps.
"""
        ),
        (
            "human",
            "{query}"
        ),
    ]
)

planner_chain = planner_prompt | llm


def planner_agent(state: ResearchState) -> ResearchState:

    query = state["query"]

    response = planner_chain.invoke(
        {
            "query": query
        }
    )

    state["plan"] = response.content

    return state