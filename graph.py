from langgraph.graph import StateGraph, START, END
from state import ResearchState
from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.pdf_agent import pdf_agent
from agents.validator import validator_agent
from agents.summarizer import summary_agent

workflow = StateGraph(ResearchState)

workflow.add_node('planner', planner_agent)
workflow.add_node('research', researcher_agent)
workflow.add_node('pdf', pdf_agent)
workflow.add_node('validator', validator_agent)
workflow.add_node('summarizer', summary_agent)

workflow.add_edge(START, "planner")
workflow.add_edge("planner", "research")
workflow.add_edge("research", "pdf")
workflow.add_edge("pdf", "validator")
workflow.add_edge("validator", "summarizer")
workflow.add_edge("summarizer", END)

graph = workflow.compile()