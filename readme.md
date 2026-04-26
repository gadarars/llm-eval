# LLM Eval 🤖

A tool that uses **Cohere** to evaluate the quality of **Ollama** (local LLM) responses.

## What it does
- Sends questions to Ollama (llama3.2) running locally
- Cohere evaluates each answer on 4 metrics:
  - Relevance
  - Fluency
  - Accuracy
  - Completeness
- Saves results to JSON with an average score

## Setup

### Requirements
- Python 3.10+
- Ollama installed → https://ollama.com
- Cohere API key → https://dashboard.cohere.com

### Installation
```bash
git clone https://github.com/yourusername/llm-eval
cd llm-eval
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
ollama pull llama3.2
```

### Configuration
Create a `.env` file: