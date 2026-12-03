"""Model choice. Free open-weight models on Groq, one per role so each stays inside its own
free-tier token budget. With no GROQ_API_KEY a local Ollama model is used for every role."""
import os

from crewai import LLM

ROLE_MODELS = {                      # Groq model ids (all open weights)
    "reader": "qwen/qwen3.8-27b",        # job post -> requirements
    "matcher": "openai/gpt-oss-120b",    # requirement -> evidence in the CV
    "writer": "openai/gpt-oss-20b",      # better CV bullets, interview questions
    "coach": "qwen/qwen3.8-27b",         # feedback on interview answers
}
SPEECH_MODEL = "whisper-large-v3-turbo"


def load_env(path=".env"):
    try:
        for line in open(path):
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.strip().split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))
    except FileNotFoundError:
        pass


def get_llm(role: str) -> LLM:
    load_env()
    if os.getenv("GROQ_API_KEY"):
        model = os.getenv(f"MODEL_{role.upper()}", ROLE_MODELS[role])
        extra = {"reasoning_effort": "low"} if "gpt-oss" in model else {}
        return LLM(model=f"openai/{model}", base_url="https://api.groq.com/openai/v1",
                   api_key=os.environ["GROQ_API_KEY"], temperature=0, context_window_size=32768, **extra)
    return LLM(model=os.getenv("LOCAL_MODEL", "ollama/qwen2.5:14b"), base_url="http://localhost:11434",
               temperature=0, context_window_size=32768)


def model_label() -> str:
    load_env()
    if os.getenv("GROQ_API_KEY"):
        return ", ".join(sorted(set(m.split("/")[-1] for m in ROLE_MODELS.values()))) + " on Groq"
    return os.getenv("LOCAL_MODEL", "ollama/qwen2.5:14b") + " (local)"
