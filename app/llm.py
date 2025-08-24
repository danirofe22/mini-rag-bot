from openai import OpenAI
from app.config import OPENAI_API_KEY, MODEL_NAME

_client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = (
    "Eres un asistente de atención al cliente. "
    "Usa SOLO la información del Contexto. "
    "Si la respuesta no está en el contexto, dilo y ofrece derivar a un humano."
)

def llm_with_context(user_msg: str, context: list[str]) -> str:
    ctx = "\n\n".join(f"- {c}" for c in context)
    prompt = f"Contexto:\n{ctx}\n\nPregunta: {user_msg}"
    resp = _client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    return resp.choices[0].message.content.strip()
