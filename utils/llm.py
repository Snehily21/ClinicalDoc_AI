
from langchain_openai import ChatOpenAI

from config import (
    LLM_PROVIDER,
    OPENAI_API_KEY,
    LLM_MODEL,
    TEMPERATURE,
    MAX_TOKENS
)

from utils.logger import get_logger

logger = get_logger(__name__)


_llm = None


def get_llm():
    """
    Returns a singleton LLM instance.
    """

    global _llm

    if _llm is not None:
        return _llm

    try:

        if LLM_PROVIDER.lower() == "openai":

            _llm = ChatOpenAI(
                model=LLM_MODEL,
                api_key=OPENAI_API_KEY,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )

        else:

            raise ValueError(
                f"Unsupported LLM Provider: {LLM_PROVIDER}"
            )

        logger.info(
            f"LLM initialized successfully: {LLM_MODEL}"
        )

        return _llm

    except Exception as e:

        logger.exception(
            "Failed to initialize LLM."
        )

        raise RuntimeError(
            "LLM initialization failed."
        ) from e