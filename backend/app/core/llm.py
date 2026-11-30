
from functools import lru_cache

from openai import OpenAI
from langchain_openai import ChatOpenAI

from app.core.config import get_settings


@lru_cache
def get_llm_client():
    settings = get_settings()

    return OpenAI(
        api_key=settings.aicredits_api_key.get_secret_value(),
        base_url=settings.aicredits_base_url,
    )


@lru_cache
def get_chat_model():
    settings = get_settings()

    return ChatOpenAI(
        model=settings.llm_model,
        api_key=settings.aicredits_api_key.get_secret_value(),
        base_url=settings.aicredits_base_url,
        temperature=0,
    )


def generate_response(prompt: str) -> str:
    client = get_llm_client()
    settings = get_settings()

    response = client.chat.completions.create(
        model=settings.llm_model,
        messages=[
            {
                "role": "system",
                "content": "You are ResearchPilot, an intelligent AI research assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    answer = response.choices[0].message.content

    if not answer:
        raise RuntimeError("The AI returned an empty response.")

    return answer
