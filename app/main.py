from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from app.rag import ingest_folder, retrieve
from app.llm import llm_with_context

app = FastAPI(title="Chatbot con RAG")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # tu frontend React
    allow_methods=["*"], allow_headers=["*"]
)

class ChatRequest(BaseModel):
    q: str

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/ingest")
def ingest():
    return ingest_folder()

@app.post("/chat")
def chat(payload: ChatRequest):
    q = payload.q.strip()
    if not q:
        return JSONResponse(status_code=400, content={"error": "Pregunta vacía"})
    hits = retrieve(q, k=4)
    context = [t for t, _ in hits]
    answer = llm_with_context(q, context)
    citations = [{"source": m["source"], "idx": m["idx"]} for _, m in hits]
    return {"answer": answer, "citations": citations}
