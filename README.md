# Document Summarizer & RAG Chatbot for College Notes

This is an AI-powered web application that allows students to upload their notes (PDF, Images, Text), extracts the content, and provides a chatbot interface to ask questions and generate summaries.

## Features
- **Multi-format Support**: PDF, Images (OCR), Text.
- **RAG Chatbot**: Ask questions based on your notes using OpenAI and Vector Search.
- **Summarization**: Generate summaries of your notes.
- **Source Citations**: See which part of the document was used to answer your question.

## Tech Stack
- **Backend**: FastAPI, Python
- **Frontend**: Streamlit
- **AI/ML**: Sentence Transformers, **Ollama (Llama 3)**, ChromaDB, Tesseract OCR

## Setup Instructions

### Prerequisites
- Python 3.8+
- Tesseract OCR installed (for image support)
- **Ollama** installed and running (for local LLM)

### Installation

1.  **Clone/Download the repository**.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Setup Ollama**:
    - Download [Ollama](https://ollama.com/).
    - Run `ollama pull llama3` (or your preferred model).
    - Ensure Ollama is running (`ollama serve`).
4.  **Configure Environment**:
    - Open `.env` file.
    - Set `OLLAMA_MODEL=llama3` (or the model you pulled).

### Running the Application

1.  **Start the Backend**:
    Open a terminal and run:
    ```bash
    cd app/backend
    uvicorn main:app --reload
    ```
    The API will run at `http://localhost:8000`.

2.  **Start the Frontend**:
    Open a **new** terminal and run:
    ```bash
    streamlit run app/frontend/app.py
    ```
    The app will open in your browser at `http://localhost:8501`.

## Usage
1.  Go to the Streamlit app in your browser.
2.  Upload a PDF or Image in the sidebar.
3.  Click "Process Document".
4.  Once processed, type a question in the chat box or use the Summarization tool in the sidebar.
