from typing import Annotated
from fastapi import Depends
from openai import AsyncOpenAI
from app.config.settings import settings
from app.dependencies.openai import (
    get_openai_client
)
from app.services.search_service import (
    SearchService,
    get_search_service
)

class ChatService:

    def __init__(
        self,
        client: AsyncOpenAI,
        search_service: SearchService
    ):
        self.client = client
        self.search_service = search_service

    async def chat(
        self,
        question: str
    ):

        documents = (
            await self.search_service.search(
                question
            )
        )

        context = "\n\n".join(
            [
                doc["content"]
                for doc in documents
            ]
        )

        response = await self.client.chat.completions.create(
            model=settings.CHAT_MODEL,
            messages=[
                {
                    "role": "system",
                    "content":
                    """
                    You are a helpful assistant.

                    Answer only from the provided context.

                    If the answer cannot be found
                    in the context, say:

                    'I could not find the answer
                    in the provided documents.'
                    """
                },
                {
                    "role": "user",
                    "content":
                    f"""
                    Context:

                    {context}

                    Question:

                    {question}
                    """
                }
            ],
            temperature=0
        )

        return {
            "answer":
                response
                .choices[0]
                .message
                .content,
            "sources":
                [
                    {
                        "document_name":
                            doc["document_name"],
                        "chunk_id":
                            doc["chunk_id"]
                    }
                    for doc in documents
                ]
        }
    
def get_chat_service(
    client: Annotated[
        AsyncOpenAI,
        Depends(get_openai_client)
    ],
    search_service: Annotated[
        SearchService,
        Depends(get_search_service)
    ]
):
    return ChatService(
        client,
        search_service
    )