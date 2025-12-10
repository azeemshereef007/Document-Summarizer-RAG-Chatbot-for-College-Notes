import streamlit as st
import requests
import os

# Backend URL
API_URL = "http://localhost:8000"

st.set_page_config(page_title="Doc Summarizer & Chatbot", layout="wide")

st.title("📄 Document Summarizer & RAG Chatbot")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "processed_files" not in st.session_state:
    st.session_state.processed_files = []

# Sidebar
with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt", "png", "jpg"])
    
    if uploaded_file is not None:
        if st.button("Process Document"):
            with st.spinner("Processing..."):
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                try:
                    response = requests.post(f"{API_URL}/upload", files=files)
                    if response.status_code == 200:
                        data = response.json()
                        st.success(f"File processed! {data['chunks_count']} chunks indexed.")
                        st.session_state.processed_files.append(uploaded_file.name)
                    else:
                        st.error(f"Error: {response.json().get('detail', 'Unknown error')}")
                except Exception as e:
                    st.error(f"Connection error: {e}")

    st.divider()
    st.header("Summarization")
    summary_text = st.text_area("Paste text to summarize (or use uploaded content context in future)", height=150)
    if st.button("Generate Summary"):
        if summary_text:
            with st.spinner("Summarizing..."):
                try:
                    response = requests.post(f"{API_URL}/summary", params={"text": summary_text})
                    if response.status_code == 200:
                        st.subheader("Summary")
                        st.write(response.json().get("summary"))
                    else:
                        st.error("Error generating summary")
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter text to summarize.")

# Main Chat Interface
st.header("Chat with your Notes")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sources" in message:
            with st.expander("View Sources"):
                for source in message["sources"]:
                    st.write(f"- {source.get('source', 'Unknown')}")

if prompt := st.chat_input("Ask a question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(f"{API_URL}/chat", params={"query": prompt})
                if response.status_code == 200:
                    data = response.json()
                    answer = data.get("answer", "No answer found.")
                    sources = data.get("sources", [])
                    
                    st.markdown(answer)
                    if sources:
                        with st.expander("View Sources"):
                            for source in sources:
                                st.write(f"- {source.get('source', 'Unknown')}")
                    
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": answer,
                        "sources": sources
                    })
                else:
                    st.error("Error getting response from backend.")
            except Exception as e:
                st.error(f"Error: {e}")
