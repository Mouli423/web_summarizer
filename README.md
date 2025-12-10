## Web-Based Text Summarizer using LangChain and Groq

- This project is a simple and efficient web-based text summarization tool built using LangChain, Groq LLMs, and Streamlit.

- It allows users to input any valid URL, automatically fetches the page content, processes it, and generates a concise summary using LangChain’s summarization pipeline.

- This project demonstrates how text summarization techniques work in practice, especially following the "Stuff" summarization method from LangChain.

### Features

- Enter any website URL and get an instant summary

- Automatic content loading and text extraction

- Recursive character-based text splitting

- LangChain Summarization Chain (Stuff method)

- Groq LLM integration for fast, efficient inference

- Clean and minimal Streamlit UI

- Easy to extend with more summarization techniques (map-reduce, refine, rerank)

### Tech Stack

- Python

- Streamlit — web UI

- LangChain — text processing and summarization pipeline

- Groq API — LLM inference

- BeautifulSoup / Web loaders — content extraction