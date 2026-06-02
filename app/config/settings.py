from dotenv import load_dotenv
import os

load_dotenv()

class Settings:

    STORAGE_ACCOUNT_URL: str = os.getenv(
        "STORAGE_ACCOUNT_URL"
    )

    STORAGE_CONTAINER_NAME: str = os.getenv(
        "STORAGE_CONTAINER_NAME"
    )

    KEY_VAULT_URL: str = os.getenv(
        "KEY_VAULT_URL"
    )

    FOUNDRY_SECRET_NAME: str = os.getenv(
        "FOUNDRY_SECRET_NAME"
    )

    OPENAI_BASE_URL: str = os.getenv(
        "OPENAI_BASE_URL"
    )

    EMBEDDING_MODEL: str = os.getenv(
        "EMBEDDING_MODEL"
    )

    CHAT_MODEL: str = os.getenv(
        "CHAT_MODEL"
    )

    SEARCH_ENDPOINT: str = os.getenv(
        "SEARCH_ENDPOINT"
    )

    SEARCH_INDEX_NAME: str = os.getenv(
        "SEARCH_INDEX_NAME"
    )

    DEBUG: bool = (
        os.getenv(
            "DEBUG",
            "false"
        ).lower() == "true"
    )

settings = Settings()