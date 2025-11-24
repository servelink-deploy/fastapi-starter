import httpx
from typing import Any, Dict, List, Optional

async def fetch_posts() -> List[Dict[str, Any]]:
    """Fetches posts from JSONPlaceholder."""
    url = "https://jsonplaceholder.typicode.com/posts"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()

async def fetch_random_user() -> Dict[str, Any]:
    """Fetches a random user from RandomUser.me."""
    url = "https://randomuser.me/api/"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()

async def fetch_cat_fact() -> Dict[str, Any]:
    """Fetches a random cat fact."""
    url = "https://catfact.ninja/fact"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()
