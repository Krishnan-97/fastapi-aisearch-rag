from typing import Annotated
from fastapi import Depends
from azure.identity import DefaultAzureCredential
from azure.storage.blob.aio import BlobServiceClient
from app.dependencies.azure_credential import (
    get_azure_credential
)
from app.config.settings import settings

blob_service_client = None

def get_blob_service_client(
    credential: Annotated[
        DefaultAzureCredential,
        Depends(get_azure_credential)
    ]
):

    global blob_service_client

    if blob_service_client is None:

        blob_service_client = BlobServiceClient(
            account_url=settings.STORAGE_ACCOUNT_URL,
            credential=credential
        )

    return blob_service_client