from fastapi import FastAPI
from app.routers import public_data

app = FastAPI(
    title="Basic FastAPI with External APIs",
    description="A simple API that aggregates data from public sources.",
    version="1.0.0"
)

app.include_router(public_data.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the API! Visit /docs for documentation."}
