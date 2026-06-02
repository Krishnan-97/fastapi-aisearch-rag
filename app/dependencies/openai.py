from typing import Annotated
from fastapi import Depends
from app.config.settings import settings
from app.dependencies.foundry_apikey import get_foundry_api_key
from openai import AsyncOpenAI


openai_client = None

def get_openai_client(
    api_key: Annotated[
        str,
        Depends(get_foundry_api_key)
    ]
):

    global openai_client

    if openai_client is None:

        openai_client = AsyncOpenAI(
            api_key=api_key,
            base_url=settings.OPENAI_BASE_URL
        )

    return openai_client