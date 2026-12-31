# Validates request and response data
# Purpose: Define the structure of incoming and outgoing data using Pydantic.

from pydantic import BaseModel,Field

# Schema for creating a new post
class PostCreate(BaseModel):
    title: str = Field(
        min_length=3,
        max_length=100
    )

    content: str = Field(
        min_length=5
    )


# Schema for updating an existing post 
class postUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=100
    )

    content: str | None = Field(
        default=None,
        min_length=5
    )   


# Schema for returning post data
class PostResponse(BaseModel):
    id: int
    title: str
    content: str    


# We have three schemas:
# - PostCreate: Validates data when creating a post.
# - PostUpdate: Validates data when updating a post.
# - PostResponse: Defines the structure of the returned post.    
