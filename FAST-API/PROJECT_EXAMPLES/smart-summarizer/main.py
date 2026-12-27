# FastAPI application and API endpoints

from fastapi import FastAPI
from models import (SummarizeRequest,
    SummarizeResponse,
    SummaryData,
    ResponseMetadata)

from services import summarize_text
import time


app=FastAPI(
    title="Smart Summarization API",
    description="An API for summarizing documents using FastAPI and Pydantic",
    version="1.0.0"
)

# --------------------------------
# HEALTH CHECK ENDPOINT
# --------------------------------
@app.get("/health")
async def health_check():
    return {
        'status': "healthy",
        "message": "API is running successfully"
    }


# --------------------------------
# SUMMARIZATION ENDPOINT
# --------------------------------

@app.post("/summarize",response_model=SummarizeResponse)
async def summarize_document(request: SummarizeRequest):

    start_time=time.perf_counter()

    # Extract document details
    title=request.document.title
    content=request.document.content


    # Extract summarization options
    summary_type= request.options.summary_type
    max_length=request.options.max_length
    language=request.options.language


    # Call business logic
    summary=summarize_text(content=content,
                           summary_type=summary_type,
                           max_length=max_length)

    # Calculate word count
    word_count=len(summary.split())

    # Calculate processing time
    processing_time=time.perf_counter() - start_time


    # Construct response
    response=SummarizeResponse(
        status="success",
        data=SummaryData(
            title=title,
            summary=summary,
            summary_type=summary_type,
            word_count=word_count
        ),
        metadata=ResponseMetadata(
            language=language,
            processing_time=round(processing_time,4)
        )
    )

    return response



# --------------------------------
# DOCUMENT RETRIEVAL ENDPOINT
# --------------------------------
@app.get("/summarize/{document_id}")
async def get_document(document_id : int):
    return {
        "document_id": document_id,
        "message": f"Document {document_id} retrieved successfully"
    }



# - uvicorn main:app --reload searches for the Uvicorn executable in your system PATH.
# - python -m uvicorn main:app --reload executes Uvicorn using the currently selected Python interpreter.