# Mini RAG Bot

Pequeño backend FastAPI que expone un chatbot con RAG (retrieval-augmented generation).

## Requisitos
- Python 3.10+
- Dependencias en `requirements.txt` (instalar con pip)

## Instalación
1. Crear y activar entorno virtual:
   - Windows (PowerShell):
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
   - Windows (cmd):
     python -m venv .venv
     .\.venv\Scripts\activate.bat
2. Instalar dependencias:
   pip install -r requirements.txt

## Ejecutar localmente
Usar uvicorn desde la raíz del proyecto:
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

El frontend esperado corre en `http://localhost:5173` (CORS configurado).

## Endpoints principales
- GET /health
  - Comprueba estado: devuelve `{"ok": true}`

- POST /ingest
  - Ingesta documentos en la base de conocimiento.
  - Ejemplo:
    curl -X POST http://localhost:8000/ingest

- POST /chat
  - Envía una pregunta y recibe respuesta con citas.
  - Body JSON: `{ "q": "tu pregunta" }`
  - Ejemplo:
    curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d "{\"q\":\"¿Qué es RAG?\"}"

## Estructura mínima
- app/main.py — servidor FastAPI
- app/rag.py — ingest y retrieval
- app/llm.py — integración con LLM
- requirements.txt — dependencias
- README.md — este archivo

## Notas
- Añadir variables de entorno y configuración del LLM según `app/llm.py`.