
from langchain_openai import OpenAIEmbeddings

from config import (
    OPENAI_API_KEY,
    EMBEDDING_MODEL,
    LLM_PROVIDER
)

from utils.logger import get_logger

logger = get_logger(__name__)

_embedding_model = None


def get_embedding_model():
    """
    Returns a singleton embedding model instance.
    """

    global _embedding_model

    if _embedding_model is not None:
        return _embedding_model

    try:

        if LLM_PROVIDER.lower() == "openai":

            _embedding_model = OpenAIEmbeddings(
                model=EMBEDDING_MODEL,
                api_key=OPENAI_API_KEY
            )

        else:
            raise ValueError(
                f"Unsupported provider: {LLM_PROVIDER}"
            )

        logger.info(
            f"Embedding model initialized: {EMBEDDING_MODEL}"
        )

        return _embedding_model

    except Exception as e:

        logger.exception(
            "Failed to initialize embedding model."
        )

        raise e