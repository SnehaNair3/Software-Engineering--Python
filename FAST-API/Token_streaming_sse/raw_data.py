
# If you need to send data without JSON encoding, use raw_data instead of data.

# This is useful for sending pre-formatted text, log lines, or special "sentinel" values like [DONE].

from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse,ServerSentEvent

app=FastAPI()


@app.get("/logs/stream", response_class=EventSourceResponse)
async def stream_logs() -> AsyncIterable[ServerSentEvent]:
    logs= [
        "2025-01-01 INFO  Application started",
        "2025-01-01 DEBUG Connected to database",
        "2025-01-01 WARN  High memory usage detected",
    ]

    for log_line in logs:
        yield ServerSentEvent(raw_data=log_line) 