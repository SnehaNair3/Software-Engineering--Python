
# One dependency can depend on another dependency.

# Imagine we have a blog application.

# Only logged-in users can access their posts.

# We need to perform two checks:
# 1. Is the user logged in?
# 2. Does the requested post belong to that user?
# Instead of putting everything into one function, we create two dependencies.


# Step 1: Check whether the user is logged in
from fastapi import HTTPException

def get_current_user():
    user={
        "id":1,
        "name":"Sneha"
    }

    if not user:
        raise HTTPException(401,'Not authenticated')

    return user


# Step 2: Check whether the post belongs to the user
from fastapi import HTTPException, Depends

def get_uer_post(
        user=Depends(get_current_user)
):
    post={
        "id": 101,
        "title": "Learning FastAPI",
        "user_id": 1
    }

    if post["user_id"] != user["id"]:
        raise HTTPException(
            404,
            "You cannot access this post!"
        )

    return post

# Our second dependency depends on the first dependency!

# Step 3: Use the dependency in an endpoint
@app.get("/my-post")
def get_my_post(
    post=Depends(get_current_user)
):
    return post