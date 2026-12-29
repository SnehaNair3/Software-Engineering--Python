from contextlib import asynccontextmanager
from typing import Any

import asyncio
import time
import httpx

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

# --------------------------------------------------
# 1. API CONFIGURATION
# --------------------------------------------------

BASE_URL = "https://jsonplaceholder.typicode.com"


# --------------------------------------------------
# 2. PYDANTIC RESPONSE MODELS
# --------------------------------------------------

class User(BaseModel):

    id: int
    name: str
    username: str
    email: str


class Post(BaseModel):
    id:int
    userId: int 
    title: str
    body: str


class Todo(BaseModel):
    id: int
    userId: int
    title: str
    completed: bool


class ResearchResponse(BaseModel):
    user: User | None
    posts: list[Post] | None
    todos: list[Todo] | None  

    execution_time: float
    execution_mode: str

    errors: dict[str,str]         



# --------------------------------------------------
# 3. FASTAPI LIFESPAN
# --------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create one reusable HTTP client when app starts
    app.state.client= httpx.AsyncClient(
        base_url=BASE_URL,
        timeout=httpx.Timeout(10.0)
    )

    print("HTTPX AsyncClient started")

    yield

    # Close client when application shuts down
    await app.state.client.aclose()

    print("HTTPX AsyncClient closed")


# --------------------------------------------------
# 4. CREATE FASTAPI APPLICATION
# --------------------------------------------------

app=FastAPI(
    title="Async Multi-API Aggregator",
    description="Fetch data from multiple APIs concurrently",
    version="1.0",
    lifespan=lifespan
)    


# --------------------------------------------------
# 5. GENERIC API FETCH FUNCTION
# --------------------------------------------------

async def fetch_data(
        client: httpx.AsyncClient,
        endpoint: str
) -> Any:

    response=await client.get(endpoint)

    # Raise exception for unsuccessful HTTP responses
    response.raise_for_status()

    return response.json()


# --------------------------------------------------
# 6. FETCH USER INFORMATION
# --------------------------------------------------

async def fetch_user(
        client: httpx.AsyncClient,
        user_id: int
):
    return await fetch_data(
        client,
        f"/users/{user_id}"
    )


# --------------------------------------------------
# 7. FETCH USER POSTS
# --------------------------------------------------

async def fetch_posts(
        client: httpx.AsyncClient,
        user_id: int
):
    return await fetch_data(
        client,
        f"/posts?userId={user_id}"
    )


# --------------------------------------------------
# 8. FETCH USER TODOS
# --------------------------------------------------

async def fetch_todos(
        client: httpx.AsyncClient,
        user_id: int
):
    return await fetch_data(
        client,
        f"/todos?userId={user_id}"
    )


# --------------------------------------------------
# 9. CONCURRENT EXECUTION
# --------------------------------------------------

async def fetch_concurrently(
        client: httpx.AsyncClient,
        user_id: int
):
    start_time=time.perf_counter()
    results=await asyncio.gather(
        fetch_user(client,user_id),
        fetch_posts(client,user_id),
        fetch_todos(client,user_id),
        return_exceptions=True
    )

    end_time=time.perf_counter()

    execution_time=end_time- start_time

    return results,execution_time



# --------------------------------------------------
# 10. SEQUENTIAL EXECUTION
# --------------------------------------------------

async def fetch_sequentially(
        client: httpx.AsyncClient,
        user_id: int
):
    start_time=time.perf_counter()

    results=[]

    operations=[
        fetch_user,
        fetch_posts,
        fetch_todos
    ]

    for operation in operations:
        try:
            result=await operation(client,user_id)
            results.append(result)
        except Exception as error:
            results.append(error)   

    end_time=time.perf_counter()

    execution_time=end_time-start_time
    return results,execution_time


# --------------------------------------------------
# 11. PROCESS API RESULTS
# --------------------------------------------------

def process_results(results):
    user=None
    posts=None
    todos=None

    errors={}

    result_names=[
        "user",
        "posts",
        "todos"
    ]

    for name,result in zip(result_names,results):
        if isinstance(result,Exception):
            errors[name]=str(result)
        else:
            if name=="user":
                user=result
            elif name=="posts":
                posts=result
            elif name=="todos":
                todos=result

    return user,posts,todos,errors   



# --------------------------------------------------
# 12. RESEARCH ENDPOINT
# --------------------------------------------------

@app.get("/research",response_model=ResearchResponse)
async def research(
    request: Request,
    user_id: int=1
):
    client=request.app.state.client

    # Execute three API calls concurrently
    results,execution_time=await fetch_concurrently(
        client,
        user_id
    )

    # Process results and handle individual failures
    user,posts,todos,errors=process_results(results)

    return ResearchResponse(
        user=user,
        posts=posts,
        todos=todos,
        execution_time=round(execution_time,3),
        execution_mode="concurrent",
        errors=errors
    )


# --------------------------------------------------
# 13. BENCHMARK ENDPOINT
# --------------------------------------------------

@app.get("/benchmark")
async def benchmark(
    request: Request,
    user_id: int=1
):
    client=request.app.state.client

    # Sequential Execution
    sequential_results,sequential_time=await fetch_sequentially(
        client,
        user_id
    )

    # Concurrent execution
    concurrent_results, concurrent_time=await fetch_concurrently(
        client,
        user_id
    )

    return {
        "user_id": user_id,
        "sequential_execution": {
            "time_seconds":round(sequential_time,3),
            "results": process_results(sequential_results)[3]
        },
        "concurrent_execution": {
            "time_seconds": round(concurrent_time,3),
            "results": process_results(concurrent_results)[3]
        },
        "performance_comparison": {
            "time_saved_seconds": round(
                sequential_time - concurrent_time,3
            )
        }
    }



# --------------------------------------------------
# 14. ROOT ENDPOINT
# --------------------------------------------------

@app.get("/")
async def home():

    return {
        "message":"Welcome to Async Multi-API Aggregator",
        "available_endpoints": [
            "/research",
            "/benchmark",
            "/docs"
        ]
    }    