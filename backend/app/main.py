from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import schemes, chat

app = FastAPI(title="Govt Schemes AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(schemes.router, prefix="/schemes")
# app.include_router(chat.router, prefix="/chat")
