from typing import Annotated
from fastapi import Depends
from openai import AsyncOpenAI
from app.config.settings import settings
from app.dependencies.openai import get_openai_client

class EmbeddingService:

    def __init__(
        self,
        client: AsyncOpenAI
    ):
        self.client = client

    async def generate_embedding(
        self,
        text: str
    ):

        response = await self.client.embeddings.create(
            model=settings.EMBEDDING_MODEL,
            input=text
        )

        return response.data[0].embedding


def get_embedding_service(
    client: Annotated[
        AsyncOpenAI,
        Depends(get_openai_client)
    ]
):
    return EmbeddingService(client)