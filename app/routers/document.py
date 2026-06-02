from typing import Annotated
from fastapi import (
    APIRouter,
    Depends,
    UploadFile
)
from app.schemas.upload_response import UploadResponse
from app.services.document_service import DocumentService, get_document_service
from app.services.index_service import IndexService, get_index_service

router = APIRouter(
    prefix="/documents",
    tags=["documents"]
)

@router.post(
    "/upload",
    response_model=UploadResponse
)
async def upload_document(
    file: UploadFile,
    service: Annotated[
    DocumentService,
    Depends(get_document_service)
]
):
    return await service.upload(file)

@router.get("/list")
async def list_files(
    document_service: Annotated[
        DocumentService,
        Depends(get_document_service)
    ]
):
    return await document_service.list_files()

@router.post("/{filename}/embed")
async def embed_document(
    filename: str,
    index_service: Annotated[
        IndexService,
        Depends(get_index_service)
    ]
):

    return await index_service.index_document(
        filename
    )
    
@router.delete(
    "/{filename}/index"
)
async def delete_document_index(
    filename: str,
    index_service: Annotated[
        IndexService,
        Depends(get_index_service)
    ]
):

    return await index_service.delete_document_index(
        filename
    )

@router.delete("/index")
async def clear_index(
    index_service: Annotated[
        IndexService,
        Depends(get_index_service)
    ]
):

    return await index_service.clear_index()
