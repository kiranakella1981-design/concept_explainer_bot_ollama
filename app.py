import streamlit as st
import os

from utils.explainer_agent import generate_explanations
#from langchain_openai import ChatOpenAI
#from langchain_community.chat_models import ChatOllama
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Concept Explainer Bot", layout="centered")
st.title("🧠 Concept Explainer Bot")
st.write("Enter any technical concept and get explanations at three levels.")

concept = st.text_input("🔍 Enter a concept", placeholder="e.g., vector embeddings")

if st.button("Explain"):
    if concept:
        with st.spinner("Thinking..."):
            response = generate_explanations(concept)
            sections = response.content.split("\n")
            for section in sections:
                if section.strip():
                    st.markdown(f"**{section.strip()}**")
    else:
        st.warning("Please enter a concept.")
