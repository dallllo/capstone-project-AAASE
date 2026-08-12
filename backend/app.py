from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.upload import router as upload_router
from routes.chat import router as chat_router
from config import settings

app = FastAPI(title="Agentic RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    # CORSMiddleware,
    # allow_origins=[
        # "http://localhost:59445",
        # "http://127.0.0.1:59445",
        # "http://localhost:*",
        # "http://127.0.0.1:*",
    # ],
    # allow_credentials=True,
    # allow_methods=["*"],
    # allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(chat_router)

@app.get("/")
def root():
    return {
        "message": "Agentic RAG Server Running 🚀"
    }