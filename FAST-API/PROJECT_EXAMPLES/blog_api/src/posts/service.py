# Contains business logic

from src.posts.schemas import PostCreate,postUpdate

# Temporary in-memory database
posts=[]

# Auto-incrementing ID
next_post_id = 1


# CREATE POST
def create_post(post_data: PostCreate):
    global next_post_id

    new_post={
        "id":next_post_id,
        "title":post_data.title,
        "content":post_data.content
    }

    posts.append(new_post)

    next_post_id+=1

    return new_post


# GET ALL POSTS
def get_all_posts():
    return posts


# GET SINGLE POST
def get_post_by_id(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            return post

    return None


# UPDATE POST
def update_post(post_id: int,post_data: postUpdate):
    post=get_post_by_id(post_id)

    update_data=post_data.model_dump(
        exclude_unset=True
    )

    for key,value in update_data.items():
        if value is not None:
            post[key]=value

    return post


# DELETE POST
def delete_post(post_id: int):
    post=get_post_by_id(post_id)

    posts.remove(post)

    return {
        "message": "Post deleted successfully."
    }

