# Validate data inside dependencies instead of repeating validation logic in every endpoint.

# Scenario
# Imagine we have a Blog API.

# A user wants to access a post using:

# GET /posts/101

# But what if post ID 101 doesn't exist?

# We need to validate whether the post exists before returning it.

# Approach 1: Without Dependency Injection

# Imagine we have three endpoints:

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    post=find_post(post_id)

    if post is None:
        raise HTTPException(404,"POst not found.")
    return post

@app.put("/posts/{post_id}")
def update_post(post_id: int):
    post=find_post(post_id)

    if post is None:
        raise HTTPException(404,"Post not found.")
    
    return {"message":"Post updated"}


@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    post=find_post(post_id)

    if post is None:
        raise HTTPException(404,"Post not found")

    return {"message":"Post deleted."}

# We are repeating the same validation logic three times!


# Approach 2: With Dependency Injection

# Instead, create a reusable dependency.

# dependencies.py
from fastapi import HTTPException

posts=[
    {"id": 101, "title": "Python"},
    {"id": 102, "title": "FastAPI"}
]

def valid_post_id(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            return post
    raise HTTPException(
        status_code=404,
        detail="Post not found"
    )    


# What does this function do?
# 1. Receives a post ID.
# 2. Searches for that post.
# 3. If the post exists, returns it.
# 4. Otherwise, raises a 404 error.
# Now let's use it.

# router.py
from fastapi import APIRouter, Depends
from src.posts.dependencies import valid_post_id

router=APIRouter()

@router.get("/posts/{post_id}")
def get_post(post=Depends(valid_post_id)):
    return post

@router.put("/posts/{post_id}")
def update_post(post=Depends(valid_post_id)):
    return {
        "message":"Post updated",
        "post":post
    }

@router.delete("/posts/{post_id}")
def delete_post(post=Depends(valid_post_id)):
    return {
        "message":'Post deleted',
        "post":post
    }

# Now all three endpoints use the same dependency.

