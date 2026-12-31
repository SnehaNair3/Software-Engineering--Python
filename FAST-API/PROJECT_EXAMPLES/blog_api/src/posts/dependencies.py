# Checks whether a post exists

# Purpose: Check whether a requested post exists.
# This is where we implement Dependency Injection.

from typing import Annotated
from fastapi import Depends, HTTPException

from src.posts.service import get_post_by_id

# Dependency function
def valid_post_id(post_id: int):
    post=get_post_by_id(post_id)

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found."
        )

    return post

# Reusable dependency using Annotated
PostDep=Annotated[
    dict,
    Depends(valid_post_id)
]