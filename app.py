import sys
from pathlib import Path
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent))

from llm.openai_client import OpenAIClient
from agents.generator_agent import GeneratorAgent
from agents.reviewer_agent import ReviewerAgent
from orchestrator.pipeline import AgentPipeline
from schemas.models import GeneratorInput

# Initialize LLM client and agents
llm_client = OpenAIClient()
generator = GeneratorAgent(llm_client)
reviewer = ReviewerAgent()
pipeline = AgentPipeline(generator, reviewer)

# UI
st.set_page_config(page_title="AI Educational Content Generator", layout="wide")
st.title("🧠 AI Educational Content Generator")

# Sidebar inputs
st.sidebar.header("Input Parameters")
grade = st.sidebar.number_input("Grade", min_value=1, max_value=12, value=4)
topic = st.sidebar.text_input("Topic", value="Types of angles")

if st.sidebar.button("Generate Content"):
    input_data = GeneratorInput(grade=grade, topic=topic)
    with st.spinner("Generating content..."):
        result = pipeline.run(input_data)

    st.subheader("🟢 Generator Output")
    st.json(result["generator_output"])

    st.subheader("🟡 Reviewer Output")
    st.json(result["reviewer_output"])

    st.subheader("🔁 Refined Output")
    if result["refined_output"]:
        st.json(result["refined_output"])
    else:
        st.info("No refinement needed ✅")
