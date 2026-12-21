
"""Main application file for the PromptOps FastAPI backend."""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from database.db_connection import get_db_connection


app = FastAPI(
    title="PromptOps API",
    description="Backend API for the PromptOps platform.",
    version="1.0.0"
)


class PromptCreate(BaseModel):
    """Define the information required to create a prompt."""

    prompt_name: str = Field(min_length=1)
    description: str | None = None


@app.get("/")
def home():
    """Return a welcome message from the PromptOps API."""
    return {"message": "Welcome to PromptOps API"}


@app.get("/health")
def health_check():
    """Check whether the PromptOps API is running."""
    return {"status": "healthy"}


@app.post("/prompts", status_code=status.HTTP_201_CREATED)
def create_prompt(prompt: PromptCreate):
    """Create a new prompt and save it in the database."""

    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO prompts (prompt_name, description)
                    VALUES (%s, %s)
                    RETURNING prompt_id, prompt_name, description, created_at;
                    """,
                    (prompt.prompt_name, prompt.description)
                )

                new_prompt = cur.fetchone()

        return {
            "prompt_id": new_prompt[0],
            "prompt_name": new_prompt[1],
            "description": new_prompt[2],
            "created_at": new_prompt[3]
        }

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create prompt."
        )


@app.get("/prompts")
def get_prompts():
    """Retrieve all prompts stored in the database."""

    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT prompt_id, prompt_name, description, created_at
                    FROM prompts
                    ORDER BY prompt_id;
                """)

                prompts = cur.fetchall()

        return [
            {
                "prompt_id": prompt[0],
                "prompt_name": prompt[1],
                "description": prompt[2],
                "created_at": prompt[3]
            }
            for prompt in prompts
        ]

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to retrieve prompts."
        )
