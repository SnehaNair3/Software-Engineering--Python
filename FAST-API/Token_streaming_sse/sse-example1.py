from collections.abc import AsyncIterable, Iterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse
from pydantic import BaseModel

app=FastAPI()

class Item(BaseModel):
    name: str
    description: str | None


items=[
    Item(name="Plumbus", description="A multi-purpose household device."),
    Item(name="Portal Gun", description="A portal opening device."),
    Item(name="Meeseeks Box", description="A box that summons a Meeseeks."),
]  


@app.get("/items/stream",response_class=EventSourceResponse)
async def sse_items() -> AsyncIterable[Item]:
    for item in items:
        yield item


# Each yielded item is encoded as JSON and sent in the data: field of an SSE event.
@app.get("/items/stream-no-async",response_class=EventSourceResponse)
def sse_items_no_async() -> Iterable[Item]:
    for item in items:
        yield item


# No Return Type
# You can also omit the return type.
#  FastAPI will use the jsonable_encoder to convert the data and send it.
@app.get("/items/stream-no-annotation",response_class=EventSourceResponse)
async def sse_items_no_annotation():
    for item in items:
        yield item




