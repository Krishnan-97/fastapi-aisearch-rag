from fastapi import Depends, FastAPI

from app.routers import chat, embed, search
from .routers import document
from app.exceptions.document_exceptions import (
    FileAlreadyExistsException,
    InvalidFileException
)
from app.exceptions.handlers import (
    file_exists_exception_handler,
    invalid_file_exception_handler
)
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:3000",
]


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(
    FileAlreadyExistsException,
    file_exists_exception_handler
)

app.add_exception_handler(
    InvalidFileException,
    invalid_file_exception_handler
)

app.include_router(
    document.router
)

app.include_router(
    embed.router
)

app.include_router(
    search.router
)

app.include_router(
    chat.router
)

@app.get("/")
async def root():
    return {"message": "ok"}