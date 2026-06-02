from azure.identity import DefaultAzureCredential

credential = DefaultAzureCredential()

def get_azure_credential():
    return credential