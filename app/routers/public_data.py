from fastapi import APIRouter, HTTPException
from app.services import external

router = APIRouter(
    prefix="/public",
    tags=["Public Data"]
)

@router.get("/posts")
async def get_posts():
    """Get a list of posts from JSONPlaceholder."""
    try:
        return await external.fetch_posts()
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"External service unavailable: {str(e)}")

@router.get("/random-user")
async def get_random_user():
    """Get a random user."""
    try:
        return await external.fetch_random_user()
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"External service unavailable: {str(e)}")

@router.get("/cat-fact")
async def get_cat_fact():
    """Get a random cat fact."""
    try:
        return await external.fetch_cat_fact()
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"External service unavailable: {str(e)}")
