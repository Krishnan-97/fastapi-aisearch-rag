from typing import Annotated
from fastapi import Depends
from app.config.settings import settings
from app.dependencies.keyvault import get_key_vault_client
from azure.keyvault.secrets import SecretClient


foundry_api_key = None

def get_foundry_api_key(
    key_vault_client: Annotated[
        SecretClient,
        Depends(get_key_vault_client)
    ]
):

    global foundry_api_key

    if foundry_api_key is None:

        foundry_api_key = (
            key_vault_client.get_secret(
                settings.FOUNDRY_SECRET_NAME
            ).value
        )

    return foundry_api_key