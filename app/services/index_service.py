import uuid
from typing import Annotated
from fastapi import Depends
from azure.storage.blob.aio import BlobServiceClient
from azure.search.documents.aio import SearchClient
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
from app.config.settings import settings
from app.dependencies.storage import (
    get_blob_service_client
)
from app.dependencies.aisearch import (
    get_search_client
)
from app.services.embedding_service import (
    EmbeddingService,
    get_embedding_service
)

class IndexService:

    def __init__(
        self,
        blob_service_client: BlobServiceClient,
        embedding_service: EmbeddingService,
        search_client: SearchClient
    ):
        self.blob_service_client = (
            blob_service_client
        )

        self.embedding_service = (
            embedding_service
        )

        self.search_client = (
            search_client
        )

        self.splitter = (
            RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
        )

    async def _get_content(
        self,
        filename: str
    ) -> str:

        blob_client = (
            self.blob_service_client.get_blob_client(
                container=settings.STORAGE_CONTAINER_NAME,
                blob=filename
            )
        )

        stream = await blob_client.download_blob()

        content = await stream.readall()

        return content.decode("utf-8")

    async def index_document(
        self,
        filename: str
    ):

        content = await self._get_content(
            filename
        )

        chunks = (
            self.splitter.split_text(
                content
            )
        )

        documents = []

        for index, chunk in enumerate(chunks):

            embedding = (
                await self.embedding_service
                .generate_embedding(chunk)
            )

            documents.append(
                {
                    "id": str(uuid.uuid4()),
                    "document_name": filename,
                    "chunk_id": str(index),
                    "content": chunk,
                    "content_vector": embedding
                }
            )

        result = (
            await self.search_client.upload_documents(
                documents=documents
            )
        )

        return {
            "filename": filename,
            "chunks": len(chunks),
            "documents_uploaded": len(result)
        }
    
    async def clear_index(
        self
    ):

        results = await self.search_client.search(
            search_text="*",
            select=["id"],
            top=1000
        )

        docs = []

        async for result in results:

            docs.append(
                {
                    "id": result["id"]
                }
            )

        if not docs:

            return {
                "documents_deleted": 0
            }

        delete_result = (
            await self.search_client.delete_documents(
                documents=docs
            )
        )

        return {
            "documents_deleted": len(
                delete_result
            )
        }
    
    async def delete_document_index(
        self,
        filename: str
    ):

        results = await self.search_client.search(
            search_text="*",
            filter=f"document_name eq '{filename}'",
            select=["id"]
        )

        docs = []

        async for result in results:

            docs.append(
                {
                    "id": result["id"]
                }
            )

        if not docs:

            return {
                "filename": filename,
                "documents_deleted": 0
            }

        delete_result = (
            await self.search_client.delete_documents(
                documents=docs
            )
        )

        return {
            "filename": filename,
            "documents_deleted": len(delete_result)
        }


def get_index_service(
    blob_service_client: Annotated[
        BlobServiceClient,
        Depends(get_blob_service_client)
    ],
    embedding_service: Annotated[
        EmbeddingService,
        Depends(get_embedding_service)
    ],
    search_client: Annotated[
        SearchClient,
        Depends(get_search_client)
    ]
):
    return IndexService(
        blob_service_client=blob_service_client,
        embedding_service=embedding_service,
        search_client=search_client
    )