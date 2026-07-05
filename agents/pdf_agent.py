from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from state import ResearchState
from tools.pdf_reader import extract_pdf_text

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

pdf_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a Senior Document Analyst.

Your responsibility is to analyse the provided document.

Rules:

1. Use ONLY the supplied document.
2. Do not hallucinate.
3. If information is unavailable, clearly mention it.
4. Organize your response into:

- Executive Summary
- Key Findings
- Important Statistics
- Risks
- Recommendations
"""
    ),
    (
        "human",
        """
User Query:
{query}

Document:
{document}
"""
    )
])

pdf_chain = pdf_prompt | llm


def pdf_agent(state: ResearchState) -> ResearchState:

    query = state["query"]
    pdf_path = state["pdf_path"]
    
    # No PDF uploaded
    if not pdf_path:
        state["pdf_insights"] = ["No PDF was uploaded."]
        return state

    try:
        document_text = extract_pdf_text(pdf_path)

    except ValueError:
        state["pdf_insights"] = [
            "No readable text found in the uploaded PDF."
        ]
        return state

    response = pdf_chain.invoke(
        {
            "query": query,
            "document": document_text
        }
    )

    state["pdf_insights"] = [response.content]

    return state