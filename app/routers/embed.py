from typing import Annotated
from fastapi import APIRouter, Depends
from app.schemas.test_embed_request import TestEmbedRequest
from app.services.embedding_service import EmbeddingService, get_embedding_service

router = APIRouter(
    prefix="/embed",
    tags=["embed"]
)

@router.post("/test")
async def test_embedding(
    request: TestEmbedRequest,
    embedding_service: Annotated[
        EmbeddingService,
        Depends(get_embedding_service)
    ]
):

    embedding = (
        await embedding_service.generate_embedding(
            request.text
        )
    )

    return {
        "dimensions": len(embedding)
    }