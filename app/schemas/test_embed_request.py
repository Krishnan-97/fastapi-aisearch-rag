from pydantic import BaseModel

class TestEmbedRequest(BaseModel):
    text: str