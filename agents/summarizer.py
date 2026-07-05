from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from state import ResearchState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    temperature=0
)
summary_prompt = ChatPromptTemplate.from_messages([
    (
           "system",
            """
You are a Senior Business Consultant.

Your responsibility is to prepare a professional executive report.

Use all the provided information.

Structure your response as:

1. Executive Summary
2. Key Insights
3. Validated Findings
4. Recommendations
5. Conclusion

Keep the report concise and professional.
"""
    ),
    ( "human",
        """
User Query:
{query}
Web Search Results:
{research}
PDF Insights:
{pdf}
Validation Notes:
{validation}
"""
    )
])
summary_chain = summary_prompt | llm

def summary_agent(state: ResearchState) -> ResearchState:
    query = state['query']
    research = "\n".join(state['research_results'])
    pdf = "\n".join(state['pdf_insights'])
    validation = "\n".join(state['validation_notes'])
    response = summary_chain.invoke({
        "query": query,
        "research": research,
        "pdf": pdf,
        "validation": validation
    })
    state['summary'] = response.content
    return state
