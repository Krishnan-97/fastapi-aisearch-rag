from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions.document_exceptions import (
    FileAlreadyExistsException,
    InvalidFileException
)

async def file_exists_exception_handler(
    request: Request,
    exc: FileAlreadyExistsException
):

    return JSONResponse(
        status_code=409,
        content={
            "detail": (
                f"File '{exc.filename}' "
                "already exists"
            )
        }
    )

async def invalid_file_exception_handler(
    request: Request,
    exc: InvalidFileException
):

    return JSONResponse(
        status_code=400,
        content={
            "detail": exc.message
        }
    )