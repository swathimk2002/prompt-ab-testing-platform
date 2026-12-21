"""Main application file for the PromptOps FastAPI backend."""

from fastapi import FastAPI


app = FastAPI(
    title="PromptOps API",
    description="Backend API for the PromptOps platform.",
    version="1.0.0"
)


@app.get("/")
def home():
    """Return a welcome message from the PromptOps API."""
    return {"message": "Welcome to PromptOps API"}

@app.get("/health")
def health_check():
    """Check whether the PromptOps API is running."""
    return {"status": "healthy"}