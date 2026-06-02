from typing import Annotated
from fastapi import Depends
from azure.search.documents.aio import SearchClient
from azure.search.documents.models import (
    VectorizedQuery
)
from app.dependencies.aisearch import (
    get_search_client
)
from app.services.embedding_service import (
    EmbeddingService,
    get_embedding_service
)

class SearchService:

    def __init__(
        self,
        search_client: SearchClient,
        embedding_service: EmbeddingService
    ):
        self.search_client = search_client
        self.embedding_service = embedding_service

    async def search(
        self,
        question: str,
        top: int = 3
    ):

        query_embedding = (
            await self.embedding_service
            .generate_embedding(question)
        )

        vector_query = VectorizedQuery(
            vector=query_embedding,
            k_nearest_neighbors=top,
            fields="content_vector"
        )

        results = await self.search_client.search(
            search_text=None,
            vector_queries=[vector_query],
            select=[
                "document_name",
                "chunk_id",
                "content"
            ]
        )

        documents = []

        async for result in results:

            documents.append(
                {
                    "score": result["@search.score"],
                    "document_name": result["document_name"],
                    "chunk_id": result["chunk_id"],
                    "content": result["content"]
                }
            )

        return documents


def get_search_service(
    search_client: Annotated[
        SearchClient,
        Depends(get_search_client)
    ],
    embedding_service: Annotated[
        EmbeddingService,
        Depends(get_embedding_service)
    ]
):

    return SearchService(
        search_client,
        embedding_service
    )