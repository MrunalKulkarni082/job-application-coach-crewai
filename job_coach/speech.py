"""Voice answers: speech to text with the free open-weight Whisper model on Groq."""
import os

from openai import OpenAI

from .llm import load_env, SPEECH_MODEL


def transcribe(path: str) -> str:
    load_env()
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("Voice answers need a GROQ_API_KEY. Type your answer instead.")
    client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
    with open(path, "rb") as f:
        return client.audio.transcriptions.create(model=SPEECH_MODEL, file=f, language="en").text.strip()
