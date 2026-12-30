# client.py – Testing the Streaming API

# Now let's create a separate Python client to test the API.

# We'll use HTTPX asynchronous streaming.

import httpx
import asyncio

async def main():

    url = "http://127.0.0.1:8000/chat/stream"

    payload = {
        "question": "What is FastAPI?"
    }

    async with httpx.AsyncClient() as client:
        async with client.stream(
            "POST",
            url,
            json=payload
        ) as response:
            print("Status Code:", response.status_code)

            print("\nAI Response:\n")

            # Read response incrementally
            async for line in response.aiter_lines():
                if line.startswith('data:'):
                    content=content = line.removeprefix("data:").strip()
                    print(content, end=" ", flush=True)
                elif line.startswith("event:"):
                    print("\n\nEvent:", line.removeprefix("event:").strip()) 

asyncio.run(main())                       
