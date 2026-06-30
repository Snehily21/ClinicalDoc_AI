import os
from dotenv import load_dotenv

load_dotenv()


# LLM Provider


LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")

# API Keys


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


# Models


LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "gpt-4.1-mini"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "text-embedding-3-small"
)

# LLM Configuration

TEMPERATURE = float(
    os.getenv("TEMPERATURE", 0)
)

MAX_TOKENS = int(
    os.getenv("MAX_TOKENS", 1024)
)

# Chunking

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

# Retrieval

TOP_K = 5

MULTI_QUERY_COUNT = 4

RRF_K = 60

# Paths

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

UPLOAD_DIR = os.path.join(
    BASE_DIR,
    "uploaded_files"
)

VECTOR_DB_PATH = os.path.join(
    BASE_DIR,
    "vector_store",
    "faiss_index"
)

LOG_DIR = os.path.join(
    BASE_DIR,
    "logs"
)

CACHE_DIR = os.path.join(
    BASE_DIR,
    "cache"
)