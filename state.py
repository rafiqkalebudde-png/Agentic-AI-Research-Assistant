from typing import TypedDict, Annotated
from operator import add

class ResearchState(TypedDict):
    """
    Shared state passed between all LangGraph agents.
    """

    query: str
    pdf_path: str

    plan: str

    research_results: Annotated[list[str], add]

    pdf_insights: Annotated[list[str], add]

    validation_notes: Annotated[list[str], add]

    summary: str