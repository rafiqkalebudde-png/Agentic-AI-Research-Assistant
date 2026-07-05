# 🤖 Multi-Agent GenAI Research Assistant

## Project Overview

This project is a Multi-Agent AI Research Assistant developed using **LangGraph**, **Google Gemini**, **Streamlit**, and **Tavily Search API**.

The application accepts a research query and an optional PDF document, then uses multiple specialized AI agents to collaboratively research, validate, and summarize information into a structured executive report.

The system demonstrates an Agentic AI workflow where each agent performs a single responsibility while sharing information through a centralized state.

---

# Features

* Multi-Agent Architecture using LangGraph
* Planner Agent for task decomposition
* Research Agent with live web search
* PDF Analysis Agent for document understanding
* Validator Agent for cross-validation and hallucination reduction
* Summary Agent for executive report generation
* Shared State Management using LangGraph
* Streamlit Web Interface
* PDF Upload Support
* Modular and Scalable Architecture

---

# Technology Stack

* Python 3.12
* LangGraph
* LangChain
* Google Gemini 2.5 Flash
* Tavily Search API
* Streamlit
* PyMuPDF (fitz)
* python-dotenv

---

# Project Structure

```text
CX Agentic AI
│
├── agents
│   ├── planner.py
│   ├── researcher.py
│   ├── pdf_agent.py
│   ├── validator.py
│   └── summarizer.py
│
├── tools
│   ├── search.py
│   └── pdf_reader.py
│
├── app.py
├── graph.py
├── state.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# Multi-Agent Workflow

```text
                User Query
                     │
                     ▼
              Planner Agent
                     │
                     ▼
             Research Agent
                     │
                     ▼
               PDF Agent
                     │
                     ▼
            Validator Agent
                     │
                     ▼
            Summary Agent
                     │
                     ▼
             Executive Summary
```

---

# Agent Responsibilities

## Planner Agent

Responsibilities:

* Reads the user query.
* Breaks the research problem into logical research steps.
* Creates a structured research plan.

Output:

* Research Plan

---

## Research Agent

Responsibilities:

* Uses Tavily Search API.
* Collects relevant information from the web.
* Generates structured research findings.

Output:

* Research Findings

---

## PDF Agent

Responsibilities:

* Reads uploaded PDF documents.
* Extracts text using PyMuPDF.
* Uses Gemini to analyze the document.
* Produces document insights.

Output:

* PDF Insights

---

## Validator Agent

Responsibilities:

* Compares Research Agent output with PDF Agent output.
* Identifies agreements and discrepancies.
* Detects missing or conflicting information.
* Produces an overall confidence level.

Output:

* Validation Report

---

## Summary Agent

Responsibilities:

* Uses validated information from previous agents.
* Generates a concise executive summary.

Output:

* Final Executive Report

---

# Shared State Management

The project uses LangGraph's shared state to enable communication between agents.

State Variables:

* query
* pdf_path
* plan
* research_results
* pdf_insights
* validation_notes
* summary

Each agent updates only the fields it owns while reading information produced by previous agents.

---

# Tool Integration

## Tavily Search

Used by the Research Agent to retrieve real-time web information.

## PyMuPDF

Used by the PDF Agent to extract readable text from uploaded PDF documents.

---

# Multimodal Capability

The application supports PDF documents as a multimodal input.

Workflow:

1. User uploads a PDF.
2. PDF is temporarily stored.
3. PyMuPDF extracts document text.
4. Gemini analyzes the extracted content.
5. Insights are validated against web research.
6. Validated information is included in the final executive summary.

---

# Evaluation & Guardrails

The system implements prompt-based guardrails and multi-agent validation.

## Hallucination Reduction

Each agent is instructed to:

* Use only the supplied information.
* Do not invent facts.

The Validator Agent compares:

* Research Agent output
* PDF Agent output

It identifies:

* Agreements
* Discrepancies
* Missing Information

This reduces the likelihood of unsupported information appearing in the final summary.

## Confidence Scoring

The Validator Agent assigns an overall confidence level:

* High
* Medium
* Low

based on the consistency between multiple information sources.

---

# Production Considerations

## Scalability

The architecture is modular and built using independent agents.

Additional agents such as Sentiment Analysis, Risk Analysis, or Compliance Agents can be added without modifying the existing workflow.

Independent agents can also be executed in parallel to improve scalability.

---

## Quality Monitoring

Quality can be monitored through:

* Validator Agent
* Human review
* Prompt versioning
* Output evaluation

---

## Cost Optimization

Potential production optimizations include:

* Response caching
* Smaller models for simple tasks
* Eliminating duplicate API calls
* Request batching

---

## Latency Optimization

Latency can be improved through:

* Parallel agent execution
* Cached search results
* Asynchronous processing
* Optimized prompt design

---

# Customer Experience (CX) Application

This architecture can be applied to multiple Customer Experience scenarios.

Example:

Customer Complaint Investigation

1. Customer uploads complaint document.
2. Planner creates an investigation plan.
3. Research Agent retrieves relevant external information.
4. PDF Agent analyzes complaint documents.
5. Validator compares all findings.
6. Summary Agent generates an executive report.

Business Benefits:

* Faster complaint resolution
* Reduced manual investigation
* Improved response consistency
* Better customer satisfaction
* Faster management reporting

---

# Installation

Clone the repository:

```bash
git clone <repository_url>
cd CX-Agentic-AI
```

Create a virtual environment:

```bash
uv venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
TAVILY_API_KEY=YOUR_TAVILY_API_KEY
```

Run the application:

```bash
streamlit run app.py
```

---

# Sample Input

Research Question:

```
How is AI transforming Customer Experience in Banking?
```

Optional PDF:

```
Customer Experience Report.pdf
```

---

# Sample Output

* Research Plan
* Web Research Findings
* PDF Insights
* Validation Report
* Executive Summary

---

# Future Enhancements

* Parallel LangGraph execution
* Memory-enabled agents
* Vector Database integration
* Human-in-the-loop approval
* Advanced guardrail frameworks
* Multi-document analysis
* Dashboard analytics

---

# Author

**Rafiq Ahmed Kalebudde**

Multi-Agent GenAI Assessment Submission
