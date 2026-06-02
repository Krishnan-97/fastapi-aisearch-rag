from typing import Annotated
from azure.identity import DefaultAzureCredential
from azure.search.documents.aio import SearchClient
from fastapi import Depends
from app.config.settings import settings
from app.dependencies.azure_credential import get_azure_credential

search_client = None

def get_search_client(
    credential: Annotated[
        DefaultAzureCredential,
        Depends(get_azure_credential)
    ]
):

    global search_client

    if search_client is None:

        search_client = SearchClient(
            endpoint=settings.SEARCH_ENDPOINT,
            index_name=settings.SEARCH_INDEX_NAME,
            credential=credential,
            connection_verify=(
                False
                if settings.DEBUG
                else True
            )
        )

    return search_client