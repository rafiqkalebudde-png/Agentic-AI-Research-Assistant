import tempfile
import streamlit as st

from graph import graph
from state import ResearchState

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="CX Agentic AI Research Assistant",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# Title
# --------------------------------------------------

st.title("🤖 CX Agentic AI Research Assistant")

st.markdown("""
This application uses multiple AI agents to:

- 📋 Planner Agent
- 🌐 Research Agent
- 📄 PDF Analysis Agent
- ✅ Validation Agent
- 📝 Summary Agent
""")



query = st.text_area(
    "Enter your research question:",
    height=120
)

uploaded_pdf = st.file_uploader(
    "Upload PDF (Optional)",
    type=["pdf"]
)

run_button = st.button("🚀 Run Analysis")



if run_button:

    
    if not query.strip():
        st.warning("Please enter a research question.")
        st.stop()

    pdf_path = ""

    
    if uploaded_pdf is not None:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(uploaded_pdf.read())
            pdf_path = temp_file.name

    
    initial_state: ResearchState = {
        "query": query,
        "pdf_path": pdf_path,
        "plan": "",
        "research_results": [],
        "pdf_insights": [],
        "validation_notes": [],
        "summary": ""
    }

    
    try:

        with st.spinner("Running Multi-Agent Workflow..."):
           
            result = graph.invoke(initial_state)

        st.success("✅ Analysis Completed")

       

        st.header("📋 Final Summary")

        st.write(result["summary"])

        

        with st.expander("📌 Planner"):

            st.write(result["plan"])

        

        with st.expander("🌐 Research Results"):

            st.write(result["research_results"])

       

        with st.expander("📄 PDF Insights"):

            st.write(result["pdf_insights"])

       
        with st.expander("✅ Validation Notes"):

            st.write(result["validation_notes"])

    
    except Exception as e:

        st.error("Workflow Failed")

        if "RESOURCE_EXHAUSTED" in str(e):
            st.warning(
            "Gemini API quota exceeded. Please try again later or use another API key."
        )
        else:
            st.error(str(e))