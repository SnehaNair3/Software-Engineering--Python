from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
import asyncio


# Initialize FastAPI
app=FastAPI(
    title="AI Chat Streaming API",
    description="A simple AI chat simulator using Server-Sent Events",
    version="1.0.0"
)

# 1. Pydantic Model
class ChatRequest(BaseModel):
    question: str =Field(
        min_length=1,
        description="User's question"
    )


# 2. Predefined Responses
responses = {
    "python": "Python is a high-level programming language used for web development, automation, data science and artificial intelligence.",

    "fastapi": "FastAPI is a modern Python web framework used to build fast and scalable APIs. It supports asynchronous programming and automatic documentation.",

    "machine learning": "Machine Learning is a branch of artificial intelligence that enables computers to learn patterns from data and make predictions without being explicitly programmed for every task.",

    "async": "Asynchronous programming allows Python applications to handle multiple waiting operations efficiently without blocking the execution of other tasks."
}


# 3. Async Generator
async def generate_response(question: str):
    question_lower=question.lower()

    response=None

    for keyword, answer in responses.items():
        if keyword in question_lower:
            response=answer
            break

    # Default response
    if response is None:
        response= (
             "I am a simple AI chat simulator. "
            "Currently, I can answer questions about Python, "
            "FastAPI, Machine Learning and Asynchronous Programming."
        )

    # Split response into individual words 
    words=response.split()

    # Stream each word
    for word in words:
        # SSE format
        yield f"data: {word} \n\n"  

        # Simulate AI generation delay
        await asyncio.sleep(0.5)

     # Send completion event
    yield "event: done\ndata: Response completed!\n\n"



# 4. Streaming Endpoint
@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):

    return StreamingResponse(
        generate_response(request.question),
        media_type="text/event-stream",
        headers={
           "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no" 
        }
    )   


# 5. Health Check Endpoint
@app.get("/")
async def home():

    return {
        "message": "AI Chat Streaming API is running!",
        "endpoint": "/chat/stream",
        "method": "POST"
    }