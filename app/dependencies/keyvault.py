from azure.keyvault.secrets import SecretClient
from azure.identity import DefaultAzureCredential
from typing import Annotated
from fastapi import Depends
from app.config.settings import settings
from app.dependencies.azure_credential import get_azure_credential

key_vault_client = None

def get_key_vault_client(
    credential: Annotated[
        DefaultAzureCredential,
        Depends(get_azure_credential)
    ]
):

    global key_vault_client

    if key_vault_client is None:

        key_vault_client = SecretClient(
            vault_url=settings.KEY_VAULT_URL,
            credential=credential
        )

    return key_vault_client