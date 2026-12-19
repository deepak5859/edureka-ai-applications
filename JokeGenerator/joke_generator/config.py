import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq


PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env", override=False)


def create_chat_model() -> ChatGroq:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is missing. Set it in the environment or project .env file.")

    return ChatGroq(
        api_key=api_key,
        model=os.getenv("GROQ_MODEL_NAME", "openai/gpt-oss-120b"),
        temperature=0.7,
    )
