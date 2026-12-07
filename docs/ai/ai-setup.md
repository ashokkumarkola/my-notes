---
tags:
  - guide
  - ai
  - langchain
---

# AI Setup

Python packages go inside a venv: [Python environments](../languages/python/environments.md).

## LangChain + LangGraph

```bash
pip install -U langchain langgraph

# providers: install what you use
pip install langchain-openai langchain-anthropic langchain-google-genai
pip install langchain-huggingface langchain-community

pip install sentence-transformers     # embeddings
```

## Data and ML libraries

```bash
pip install numpy pandas scipy scikit-learn matplotlib pillow tiktoken
```

## Jupyter

```bash
pip install jupyterlab notebook ipykernel
jupyter lab
```

## Ollama (local LLMs)

Install script also creates and starts the `ollama` service.

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2
ollama run llama3.2
```

## Hugging Face CLI

```bash
pip install -U huggingface_hub
hf auth login
```

## Verify

```bash
python -c "import langchain, langgraph; print('ok')"
jupyter --version
ollama --version && systemctl is-active ollama
hf --help
```
