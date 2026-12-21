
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


class PromptVersionCreate(BaseModel):
    """Define the information required to create a prompt version."""

    prompt_content: str = Field(min_length=1)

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
@app.post(
    "/prompts/{prompt_id}/versions",
    status_code=status.HTTP_201_CREATED
)
def create_prompt_version(prompt_id: int, version: PromptVersionCreate):
    """Create a new version of an existing prompt."""

    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:

                cur.execute(
                    "SELECT prompt_id FROM prompts WHERE prompt_id = %s;",
                    (prompt_id,)
                )

                if cur.fetchone() is None:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Prompt not found."
                    )

                cur.execute(
                    """
                    SELECT COALESCE(MAX(version_number), 0) + 1
                    FROM prompt_versions
                    WHERE prompt_id = %s;
                    """,
                    (prompt_id,)
                )

                next_version = cur.fetchone()[0]

                cur.execute(
                    """
                    INSERT INTO prompt_versions
                    (prompt_id, version_number, prompt_content)
                    VALUES (%s, %s, %s)
                    RETURNING version_id, prompt_id, version_number,
                              prompt_content, created_at;
                    """,
                    (prompt_id, next_version, version.prompt_content)
                )

                new_version = cur.fetchone()

        return {
            "version_id": new_version[0],
            "prompt_id": new_version[1],
            "version_number": new_version[2],
            "prompt_content": new_version[3],
            "created_at": new_version[4]
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create prompt version."
        )