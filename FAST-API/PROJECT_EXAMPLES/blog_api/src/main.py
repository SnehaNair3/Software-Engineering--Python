# Initializes FastAPI

# Purpose: Initialize the FastAPI application and register the router.

from fastapi import FastAPI

from src.posts.router import router as posts_router

app=FastAPI(
    title="Blog Management API",
    description="A simple API demonstrating Clean Architecture and Dependency Injection",
    version="1.0.0"
)

# Register the posts router
app.include_router(posts_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Blog Management API"
    }


# uvicorn src.main:app --reload