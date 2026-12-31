	# Defines API endpoints
# Purpose: Define all API endpoints.

from fastapi import APIRouter

from src.posts.schemas import PostCreate,postUpdate,PostResponse

from src.posts.service import (create_post,get_all_posts,get_post_by_id,update_post,delete_post)

from src.posts.dependencies import PostDep

router=APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

# CREATE POST
@router.post("/",response_model=PostResponse,status_code=201)
def create_new_post(post_data: PostCreate):
    return create_post(post_data)


# GET ALL POSTS
@router.get("/",response_model=list[PostResponse])
def retrieve_all_posts():
    return get_all_posts()

# GET SINGLE POST
@router.get("/{post-id}",response_model=PostResponse)
def retrieve_post(post: PostDep):
    return post

# UPDATE POST
@router.put("/{post_id}",response_model=PostResponse)
def update_existing_post(
    post: PostDep,
    post_data:postUpdate
):
    return update_post(post["id"],post_data)


# DELETE POST
@router.delete("/{post_id}")
def delete_existing_post(post: PostDep):
    return delete_post(post["id"])