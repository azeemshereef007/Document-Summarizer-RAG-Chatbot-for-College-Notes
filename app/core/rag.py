import ollama
import os
from app.core.vector_store import vector_store

class RAGService:
    def __init__(self):
        # Default model, can be configured via env
        self.model = os.getenv("OLLAMA_MODEL", "llama3") 

    def generate_answer(self, query: str) -> dict:
        """Retrieves context and generates an answer using Ollama."""
        
        # 1. Retrieve relevant chunks
        results = vector_store.query(query, n_results=3)
        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        
        context = "\n\n".join(documents)
        
        # 2. Construct Prompt
        prompt = f"""You are a helpful assistant for college students. Use the following context to answer the question.
        If the answer is not in the context, say "I couldn't find the answer in the uploaded notes."
        
        Context:
        {context}
        
        Question: {query}
        
        Answer:"""
        
        # 3. Call LLM (Ollama)
        try:
            response = ollama.chat(model=self.model, messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ])
            answer = response['message']['content']
            
            return {
                "answer": answer,
                "sources": metadatas,
                "context": documents
            }
        except Exception as e:
            return {"answer": f"Error generating answer with Ollama: {str(e)}. Make sure Ollama is running.", "sources": [], "context": []}

    def generate_summary(self, text: str) -> str:
        """Generates a summary of the provided text using Ollama."""
        # Truncate text if too long for simple summary (or implement chunked summary)
        truncated_text = text[:10000] 
        
        prompt = f"""Summarize the following text for a college student. Highlight key points and concepts.
        
        Text:
        {truncated_text}
        
        Summary:"""
        
        try:
            response = ollama.chat(model=self.model, messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ])
            return response['message']['content']
        except Exception as e:
            return f"Error generating summary with Ollama: {str(e)}. Make sure Ollama is running."

rag_service = RAGService()
