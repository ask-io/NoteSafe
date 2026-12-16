from fastapi import FastAPI

app = FastAPI(
    title="NoteSafe API",
    description="Local AI Knowledge Assistant",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "NoteSafe API is running!"}

@app.get("/health")
def health():
    return {"status": "healthy"}