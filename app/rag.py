import os, glob
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import OpenAI
from app.config import OPENAI_API_KEY

EMBED_MODEL = "text-embedding-3-small"
CHROMA_DIR = ".chroma"

client = OpenAI(api_key=OPENAI_API_KEY)

def _db():
    return chromadb.PersistentClient(path=CHROMA_DIR).get_or_create_collection("docs")

def _embed(texts: list[str]):
    r = client.embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in r.data]

def ingest_folder(folder: str = "data/sources"):
    files = sorted(glob.glob(os.path.join(folder, "*")))
    if not files:
        return {"ok": False, "msg": f"No hay archivos en {folder}"}

    splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
    docs, ids, metas = [], [], []

    for fp in files:
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
        chunks = splitter.split_text(text)
        base = os.path.basename(fp)
        for i, c in enumerate(chunks):
            docs.append(c)
            ids.append(f"{base}-{i}")
            metas.append({"source": base, "idx": i})

    embs = _embed(docs)
    _db().upsert(ids=ids, documents=docs, embeddings=embs, metadatas=metas)
    return {"ok": True, "files": len(files), "chunks": len(docs)}

def retrieve(query: str, k: int = 4):
    q_emb = _embed([query])[0]
    res = _db().query(query_embeddings=[q_emb], n_results=k)
    return list(zip(res["documents"][0], res["metadatas"][0]))
