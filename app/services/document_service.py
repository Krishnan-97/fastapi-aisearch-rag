from typing import Annotated
from fastapi import Depends, UploadFile
from azure.storage.blob.aio import BlobServiceClient
from app.dependencies.storage import get_blob_service_client
from app.config.settings import settings
from app.exceptions.document_exceptions import FileAlreadyExistsException, InvalidFileException

class DocumentService:

    def __init__(
        self,
        blob_service_client: BlobServiceClient
    ):
        self.blob_service_client = blob_service_client

    async def upload(
        self,
        file: UploadFile
    ):

        if not file.filename:
            raise InvalidFileException(
                "Filename missing"
            )

        blob_client = (
            self.blob_service_client.get_blob_client(
                container=settings.STORAGE_CONTAINER_NAME,
                blob=file.filename
            )
        )

        if await blob_client.exists():
            raise FileAlreadyExistsException()

        content = await file.read()

        if not content:
            raise InvalidFileException(
                "Empty file"
            )

        await blob_client.upload_blob(
            content,
            overwrite=False,
            content_type=file.content_type
        )

        return {
            "message": "Uploaded successfully",
            "filename": file.filename,
            "content_type": file.content_type,
            "size": len(content)
        }
    
    async def list_files(self):

        container_client = (
            self.blob_service_client.get_container_client(
                settings.STORAGE_CONTAINER_NAME
            )
        )

        files = []

        async for blob in container_client.list_blobs():
            files.append({
                "filename": blob.name,
                "size": blob.size,
                "last_modified": blob.last_modified,
                "content_type": (
                    blob.content_settings.content_type
                    if blob.content_settings
                    else None
                )
            })

        return files


def get_document_service(
    blob_service_client: Annotated[
        BlobServiceClient,
        Depends(get_blob_service_client)
    ]
):
    return DocumentService(blob_service_client)