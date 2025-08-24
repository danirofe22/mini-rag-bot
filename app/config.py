import os
from dotenv import load_dotenv

load_dotenv()  # carga variables desde .env

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-5-nano")
