from typing import Annotated
from fastapi import (
    APIRouter,
    Depends
)
from app.schemas.chat_request import (
    ChatRequest
)
from app.services.chat_service import (
    ChatService,
    get_chat_service
)

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("")
async def chat(
    request: ChatRequest,
    chat_service: Annotated[
        ChatService,
        Depends(get_chat_service)
    ]
):

    return await chat_service.chat(
        request.question
    )