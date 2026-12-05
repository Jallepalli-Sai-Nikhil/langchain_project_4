from langchain_google_genai import ChatGoogleGenerativeAI

from .config import settings


llm = ChatGoogleGenerativeAI(
    model=settings.gemini.model,
    google_api_key=settings.gemini.api_key.get_secret_value(),
    temperature=settings.gemini.temperature,
    max_tokens=settings.gemini.max_tokens,
    timeout=settings.gemini.timeout,
    max_retries=settings.gemini.max_retries,
    vertexai=False,
)