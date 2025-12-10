from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
from dotenv import load_dotenv
from app.core.processor import process_file
from app.core.splitter import splitter
from app.core.vector_store import vector_store
from app.core.rag import rag_service

load_dotenv()

app = FastAPI(title="Document Summarizer & RAG Chatbot")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "API is running"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        text = process_file(contents, file.filename)
        
        if not text:
            return {"filename": file.filename, "message": "No text extracted or unsupported file type."}

        chunks = splitter.split_text(text)
        
        # Store chunks in Vector DB
        metadatas = [{"source": file.filename} for _ in chunks]
        vector_store.add_chunks(chunks, metadatas)
        
        return {
            "filename": file.filename, 
            "message": "File processed and indexed successfully", 
            "extracted_text_length": len(text),
            "chunks_count": len(chunks)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat")
async def chat(query: str):
    try:
        result = rag_service.generate_answer(query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/summary")
async def summary(text: str):
    try:
        result = rag_service.generate_summary(text)
        return {"summary": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
