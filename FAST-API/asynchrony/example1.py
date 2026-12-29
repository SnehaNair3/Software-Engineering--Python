import httpx

async def fetch_data():

    async with httpx.AsyncClient(timeout=10.0) as client:

        try:
            response=await client.get(
                "https://jsonplaceholder.typicode.com/users"
            )

            response.raise_for_status()

            return response.json()
        
        except httpx.TimeoutException:
            return {"error": "Request timed out"}
        except httpx.HTTPStatusError:
            return {"error":"HTTP request failed"}
        except httpx.RequestError:
            return {"error":"Network error"}


# - timeout=10.0: Sets a timeout for HTTP operations.
# - raise_for_status(): Raises an exception for unsuccessful HTTP status codes.
# - TimeoutException: Handles timeout errors.
# - HTTPStatusError: Handles unsuccessful HTTP responses.
# - RequestError: Handles request-related network errors.