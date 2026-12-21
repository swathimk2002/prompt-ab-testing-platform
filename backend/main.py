"""Main application file for the PromptOps FastAPI backend."""

from fastapi import FastAPI


app = FastAPI(
    title="PromptOps API",
    description="Backend API for the PromptOps platform.",
    version="1.0.0"
)