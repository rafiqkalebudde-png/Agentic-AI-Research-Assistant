from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from state import ResearchState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    temperature=0
) 
validation_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", 
         """
You are a Validation Expert. 
Your responsibility is to compare the Web Search and Pdf Analysis.
Your Tasks:
1. Compare the Web Search and Pdf Analysis.
2. Identify any discrepancies or inconsistencies between the two sources.
3. Provide a clear and concise summary of your findings.
4. Identify Agreements.
5. Give an overall confidence level:
    High/Medium/Low
Do not invent facts.
Use only the supplied information."""
),
    (
        "human",
        """
Web Search:
{research}
PDF Analysis:
{pdf}
"""
        )
    ]   
)
validator_chain = validation_prompt | llm

def validator_agent(state: ResearchState) -> ResearchState:
    research = "\n".join(state['research_results'])
    pdf = "\n".join(state['pdf_insights'])
    response = validator_chain.invoke({
        "research": research,
        "pdf": pdf
    })
    state['validation_notes'] = [response.content]
    return state