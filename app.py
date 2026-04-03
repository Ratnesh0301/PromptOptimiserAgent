import streamlit as st
from agents.graph import build_graph

st.set_page_config(page_title="Prompt Optimizer Agent", layout="wide")

st.title("🚀 AI Prompt Optimization Agent")

user_input = st.text_area("Enter your prompt:")

if st.button("Optimize & Generate"):
    graph = build_graph()

    with st.spinner("Processing..."):
        result = graph.invoke({"input": user_input})

    st.subheader("📌 Optimized Prompt")
    st.code(result["final_prompt"], language="markdown")

    st.subheader("🤖 Final Output")
    st.write(result["output"])