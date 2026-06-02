from typing import Annotated
from fastapi import (
    APIRouter,
    Depends
)
from app.schemas.search_request import (
    SearchRequest
)
from app.services.search_service import (
    SearchService,
    get_search_service
)

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.post("")
async def search(
    request: SearchRequest,
    search_service: Annotated[
        SearchService,
        Depends(get_search_service)
    ]
):

    return await search_service.search(
        request.question
    )