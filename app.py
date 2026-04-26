import streamlit as st
import ollama
import cohere
import os
from dotenv import load_dotenv

load_dotenv()
co = cohere.ClientV2(api_key=os.getenv("CO_API_KEY"))

# ===== PAGE SETUP =====
st.set_page_config(
    page_title="LLM Evaluator",
    page_icon="🤖",
    layout="wide"  # makes it use full width
)

st.title("🤖 LLM Evaluator")
st.write("Ask a question → Ollama answers → Cohere judges the answer")
st.divider()

# ===== INPUT BOX =====
question = st.text_input("Enter your question:", placeholder="e.g. What is the capital of France?")

# ===== BUTTON =====
if st.button("Evaluate", type="primary"):
    
    if not question:
        st.warning("Please enter a question first!")
    
    else:
        # two columns side by side
        col1, col2 = st.columns(2)

        # ===== LEFT SIDE - OLLAMA =====
        with col1:
            st.subheader("🦙 Ollama Response")
            
            with st.spinner("Ollama is thinking..."):
                ollama_response = ollama.chat(
                    model="llama3.2",
                    messages=[
                        {"role": "system", "content": "You are a knowledgeable expert. Always give accurate, clear and detailed answers."},
                        {"role": "user", "content": question}
                    ],
                    options={"temperature": 0.0, "seed": 42}
                )
                answer = ollama_response["message"]["content"]
            
            st.success(answer)

        # ===== RIGHT SIDE - COHERE =====
        with col2:
            st.subheader("⚖️ Cohere Evaluation")
            
            with st.spinner("Cohere is evaluating..."):
                evaluation = co.chat(
                    model="command-a-03-2025",
                    messages=[
                        {"role": "system", "content": "You are an expert evaluator. Always be strict and precise."},
                        {"role": "user", "content": f"""
Evaluate this answer using these 4 metrics each from 1 to 10:

Question: {question}
Answer: {answer}

Relevance:    X/10 - (is it answering the question?)
Fluency:      X/10 - (is the language clear?)
Correctness:  X/10 - (is the information correct?)
Completeness: X/10 - (does it fully cover the question?)

Overall Score: X/10
Overall Feedback: 2 sentences
"""}
                    ]
                )
                result = evaluation.message.content[0].text
            
            st.info(result)