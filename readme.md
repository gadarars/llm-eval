# LLM Eval 🤖

A tool that uses **Cohere** to evaluate the quality of **Ollama** (local LLM) responses.
Built with a Streamlit web UI for easy interaction.

## What it does
- Takes a question as input
- Sends it to Ollama (llama3.2) running locally
- Cohere evaluates the answer on 4 metrics:
  - **Relevance** - is it answering the question?
  - **Fluency** - is the language clear and natural?
  - **Correctness** - is the information accurate?
  - **Completeness** - does it fully cover the question?
- Shows both the Ollama response and Cohere evaluation side by side

## Demo
Left side → Ollama's answer
Right side → Cohere's evaluation with scores

## Setup

### Requirements
- Python 3.10+
- Ollama installed → https://ollama.com
- Cohere API key → https://dashboard.cohere.com

### Installation
git clone https://github.com/yourusername/llm-eval
cd llm-eval
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
ollama pull llama3.2

### Configuration
Create a .env file:
CO_API_KEY=your-cohere-api-key

### Run Web UI
streamlit run app.py

### Run Terminal Version
python -m main

## Project Structure
app.py           → Streamlit web UI
main.py          → terminal version
requirements.txt → dependencies
.env             → API keys (never pushed to git)

## Tech Stack
- Cohere - LLM evaluation judge
- Ollama - Local LLM runner  
- llama3.2 - Local model being evaluated
- Streamlit - Web UI