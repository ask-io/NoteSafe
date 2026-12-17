from fastapi import FastAPI
from app.api.documents import router as documents_router

app = FastAPI(
    title="NoteSafe API",
    description="Local AI Knowledge Assistant",
    version="0.1.0"
)

app.include_router(documents_router)


@app.get("/")
def root():
    return {"message": "NoteSafe API is running!"}


@app.get("/health")
def health():
    return {"status": "healthy"}