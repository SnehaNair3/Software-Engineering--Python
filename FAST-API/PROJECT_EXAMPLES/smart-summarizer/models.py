	# Pydantic request and response models

from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Annotated, Literal


# -------------------------------
# REQUEST MODELS
# -------------------------------

class DocumentInput(BaseModel):
    title: str = Field(...,min_length=3,description="Title of the document")
    content: str = Field(...,min_length=1,max_length=4000,description="Content of the document")


    @field_validator("content")
    @classmethod
    def validate_content(cls,value):
        if not value.strip():
            raise ValueError("Document content cannot contain only whitespace")
        return value


    @field_validator("title")
    @classmethod
    def validate_title(cls,value):
        if not value.strip():
            raise ValueError("Title cannot contain only whitespace")
        return value.strip()
        
            


class SummaryOptions(BaseModel):
    summary_type: Literal["paragraph","bullet_points"]
    max_length: int= Field(default=150,ge=50,le=500,description="Maximum number of words in summary")
    language: str = Field(default="English",min_length=2)


    @field_validator("language")
    @classmethod
    def validate_language(cls,value):
        if not value.strip():
            raise ValueError("Language cannot be empty")
        return value.strip()



class SummarizeRequest(BaseModel):
    document: DocumentInput
    options: SummaryOptions


    @model_validator(mode="after")
    def validate_request(self):
        if (self.options.summary_type == "bullet_points" and self.options.max_length < 50):
            raise ValueError("Bullet point summaries must have at least 50 words allocated")

        return self
	
	

# The strip() method in Python removes leading and trailing characters from a string. By default, it removes all whitespace (spaces, tabs, and newlines) from both ends and returns a new string without changing the original.
# if not value.strip(): checks whether a string is completely empty or contains only whitespace (spaces, tabs, or newlines).
	




# -------------------------------
# RESPONSE MODELS
# -------------------------------

class SummaryData(BaseModel):
    title: str
    summary: str
    summary_type: Literal["paragraph", "bullet_points"]
    word_count: int


class ResponseMetadata(BaseModel):
    language: str
    processing_time: float


class SummarizeResponse(BaseModel):
    status: Literal["success"]
    data: SummaryData
    metadata: ResponseMetadata	
