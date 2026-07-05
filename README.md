# 🤖 CX Agentic AI Research Assistant

A Multi-Agent AI Research Assistant built using **LangGraph**, **LangChain**, **Google Gemini**, **Tavily Search**, **PyMuPDF**, and **Streamlit**.

The application demonstrates how multiple specialized AI agents collaborate to perform web research, analyze PDF documents, validate information across multiple sources, and generate an executive summary with confidence assessment.

---

# Project Overview

The Agentic AI Research Assistant is an intelligent multi-agent system designed to automate research by combining information from web search and user-uploaded PDF documents.

Instead of relying on a single Large Language Model response, the system decomposes the problem into multiple specialized agents. Each agent performs one responsibility and passes its output through a shared LangGraph state.

The application supports:

* Web Research
* PDF Analysis
* Cross-Agent Validation
* Hallucination Detection
* Confidence Scoring
* Executive Summary Generation

---

# Features

* Multi-Agent workflow using LangGraph
* Web search using Tavily Search API
* PDF document analysis using PyMuPDF
* Google Gemini LLM integration
* Shared state management using LangGraph
* Validation layer for conflict detection
* Confidence scoring
* Streamlit user interface
* Modular architecture for scalability

---

# System Architecture

> **Insert Architecture Diagram Here**

The workflow follows the sequence below:

```text
User
   │
   ▼
Streamlit UI
   │
   ▼
LangGraph Workflow
   │
   ▼
Planner Agent
   │
   ▼
Research Agent
(Tavily Search)
   │
   ▼
PDF Agent
(PyMuPDF + Gemini)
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

Shared LangGraph State

```
ResearchState

query
pdf_path
plan
research_results
pdf_insights
validation_notes
summary
```

---

# Multi-Agent Workflow

The workflow is orchestrated using LangGraph.

## Planner Agent

Responsibilities

* Reads user query
* Creates research plan
* Defines research direction

Output

```
plan
```

---

## Research Agent

Responsibilities

* Searches the web using Tavily
* Formats search results
* Uses Gemini to generate structured research

Output

```
research_results
```

---

## PDF Agent

Responsibilities

* Reads uploaded PDF
* Extracts text using PyMuPDF
* Uses Gemini to analyse document
* Generates document insights

Output

```
pdf_insights
```

---

## Validator Agent

Responsibilities

* Compares Web Research
* Compares PDF Analysis
* Detects discrepancies
* Detects agreements
* Assigns confidence level

Output

```
validation_notes
```

---

## Summary Agent

Responsibilities

* Reads validated outputs
* Generates executive summary
* Produces final report

Output

```
summary
```

---

# Shared State

The agents communicate through a shared LangGraph state.

```python
ResearchState

query
pdf_path
plan
research_results
pdf_insights
validation_notes
summary
```

Each agent updates only the fields for which it is responsible.

This architecture keeps the workflow modular and allows new agents to be added without modifying existing ones.

---

# Technologies Used

| Technology        | Purpose               |
| ----------------- | --------------------- |
| Python            | Programming Language  |
| LangGraph         | Agent orchestration   |
| LangChain         | Prompt orchestration  |
| Google Gemini     | Large Language Model  |
| Tavily Search API | Web search            |
| PyMuPDF           | PDF extraction        |
| Streamlit         | User Interface        |
| dotenv            | Environment variables |

---

# Folder Structure

```text
Agentic-AI-Research-Assistant/

agents/
    planner.py
    researcher.py
    pdf_agent.py
    validator.py
    summarizer.py

tools/
    search.py
    pdf_reader.py

graph.py
state.py
app.py

requirements.txt
README.md
.env.example
.gitignore
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/rafiqkalebudde-png/Agentic-AI-Research-Assistant.git
```

Move into the project

```bash
cd Agentic-AI-Research-Assistant
```

Create virtual environment

```bash
uv venv
```

Activate environment

macOS/Linux

```bash
source .venv/bin/activate
```

Install dependencies

```bash
uv pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file

```
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
TAVILY_API_KEY=YOUR_TAVILY_API_KEY
```

---

# Run Application

```bash
streamlit run app.py
```

---

# Multimodal Capability (Assessment Requirement)

The system supports multimodal research by accepting both:

* User research queries
* PDF documents

The PDF Agent extracts text from uploaded PDF files using PyMuPDF and analyses the extracted content using Google Gemini.

The extracted document insights are combined with web research before validation.

This enables the application to reason over multiple information sources rather than relying solely on internet search.

---

# Evaluation & Guardrails (Assessment Requirement)

The project implements application-level guardrails to reduce hallucinations and improve response quality.

## Prompt Guardrails

Every agent is instructed to:

* Use only supplied information
* Avoid generating unsupported facts
* Clearly indicate when information is unavailable

## Cross-Agent Validation

The Validator Agent compares:

* Web Research
* PDF Analysis

Instead of trusting a single source, the validator identifies:

* Agreements
* Discrepancies
* Missing information

## Confidence Scoring

The Validator Agent assigns an overall confidence level:

* High
* Medium
* Low

based on the consistency between multiple sources.

## Hallucination Detection

If conflicting information exists between sources, the Validator Agent highlights the conflict instead of allowing unsupported conclusions to propagate into the final report.

---

# Production Thinking (Assessment Requirement)

## Scalability

The application follows a modular LangGraph architecture.

Each agent is independent and can be replaced or extended without changing the entire workflow.

Future agents such as SQL Agents, RAG Agents, or Image Analysis Agents can be integrated with minimal modifications.

---

## Quality Monitoring

Quality can be monitored through:

* Validator Agent
* Confidence Scores
* Logging
* Manual review of Low Confidence responses

---

## Cost Optimization

Cost is controlled by:

* Using Gemini Flash
* Performing a single web search per request
* Processing PDFs only when uploaded
* Modular execution of agents

---

## Latency

Current workflow executes sequentially.

Future improvements include:

* Parallel execution of independent agents
* Response caching
* Streaming responses
* Asynchronous execution

---

# Customer Experience (CX) Business Application

The architecture can be applied across multiple Customer Experience (CX) scenarios.

Examples include:

### Customer Complaints

Analyse complaint documents alongside industry information to generate validated summaries.

### Call Centre Analytics

Analyse call transcripts together with operational reports to identify recurring issues and improvement opportunities.

### Net Promoter Score (NPS)

Combine customer feedback with industry benchmarks to produce executive insights and strategic recommendations.

### Customer Feedback Analysis

Validate information across multiple sources before generating management reports.

---

# Future Enhancements

Future improvements include:

* OCR support for scanned PDFs
* Parallel LangGraph execution
* Human-in-the-loop validation
* RAG using Vector Databases
* Conversation Memory
* Multi-document analysis
* Image understanding
* Dashboard analytics
* Dedicated Guardrails Framework integration
* Observability using LangSmith

---

# Sample Workflow

1. User enters a research question.
2. User optionally uploads a PDF.
3. Planner Agent creates the research plan.
4. Research Agent performs web search.
5. PDF Agent analyses uploaded document.
6. Validator Agent compares both outputs.
7. Summary Agent generates the final executive report.

---

# Author

**Rafiq Ahmed Kalebudde**

Built as part of an Agentic AI assessment demonstrating multi-agent orchestration, multimodal document analysis, validation workflows, and production-oriented AI system design.
