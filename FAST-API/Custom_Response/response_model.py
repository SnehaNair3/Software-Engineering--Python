from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()


class Item(BaseModel):
    name: str
    description: str | None=None
    price: float
    tax: float | None=None
    tags: list[str] = []



@app.post("/items/")
async def create_item(item: Item) -> Item:
    return item


@app.get("/items/")
async def read_items() -> list[Item]:
    return [
        Item(name="Portal Gun", price=42.0),
        Item(name="Plumbus", price=32.0),
    ]



# Response MOdel

from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Item(BaseModel):
    name: str
    description: str | None=None
    price: float
    tax: float | None=None
    tages= list[str] =[]


@app.post("/items/",response_model=Item)
async def create_item(item: Item) -> Any:
    return item

@app.get("/items/",response_model=list[Item])  
async def read_items() -> Any:
    return [
       {"name": "Portal Gun", "price": 42.0},
        {"name": "Plumbus", "price": 32.0}, 
    ]  

# Notice that response_model is a parameter of the "decorator" method (get, post, etc). Not of your path operation function, like all the parameters and body.

# response_model receives the same type you would declare for a Pydantic model field, so, it can be a Pydantic model, but it can also be, e.g. a list of Pydantic models, like List[Item].

# If you declare both a return type and a response_model, the response_model will take priority and be used by FastAPI.


# Return the same input data
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app=FastAPI()

class UserIn(BaseModel):
    username: str
    password: str
    email: EmailStr
    full_name: str | None=None

# Don't do this in production!    
@app.post("/user/")
async def create_user(user: UserIn) -> UserIn:
    return user



# Add an output model
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app=FastAPI()

class UserIn(BaseModel):
    username: str
    password: str
    email: EmailStr
    full_name: str | None=None


class UserOut(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None=None


@app.post("/users/",response_model=UserOut)
async def create_user(user: UserIn) -> Any:
     return user       



# Return Type and Data Filtering

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app=FastAPI()

class BaseUser(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None=None


class UserIn(BaseUser):
    password: str


@app.post("/user/")
async def create_user(user: UserIn) -> BaseUser:
    return user




# Retuen Response
from fastapi import FastAPI, Response

app=FastAPI()

@app.get("/legacy/")
def get_legacy_data():
    data = """<?xml version="1.0"?>
    <shampoo>
    <Header>
        Apply shampoo here.
    </Header>
    <Body>
        You'll have to use soap here.
    </Body>
    </shampoo>
    """

    return Response(content=data, media_type="application/xml")

# PlainTextResponse
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

app=FastAPI()

@app.get("/",response_class=PlainTextResponse)
async def main():
    return "Hello World!!!"


# HTMLResponse
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app=FastAPI()

@app.get("/items/")
async def read_items():
   html_content = """
    <html>
        <head>
            <title>Some HTML in here</title>
        </head>
        <body>
            <h1>Look ma! HTML!</h1>
        </body>
    </html>
    """

   return HTMLResponse(content=html_content,status_code=200)


# RedirectResponse
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app=FastAPI()

@app.get("/typer")
async def redirect_typer():
    return RedirectResponse("https://typer.tiangolo.com")

# Or you can use it in the response_class parameter:
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()

@app.get("/fastapi", response_class=RedirectResponse)
async def redirect_fastapi():
    return "https://fastapi.tiangolo.com"

# In this case, the status_code used will be the default one for the RedirectResponse, which is 307.


# StreamingResponse
import anyio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app=FastAPI()

async def fake_video_streamer():
    for i in range(10):
        yield b"Some fake video bytes"
        await anyio.sleep(0)

@app.get("/")
async def main():
    return StreamingResponse(fake_video_streamer())  



# FileResponse
# Asynchronously streams a file as the response.
from fastapi import FastAPI
from fastapi.responses import FileResponse

some_file_path = "large-video-file.mp4"
app = FastAPI()

@app.get("/")
async def main():
    return FileResponse(some_file_path)

# You can also use the response_class parameter:
from fastapi import FastAPI
from fastapi.responses import FileResponse

some_file_path = "large-video-file.mp4"
app = FastAPI()

@app.get("/",response_class=FileResponse)
async def main():
    return some_file_path


# Custom response class
# You can create your own custom response class, inheriting from Response and using it.

from typing import Any

import orjson
from fastapi import FastAPI, Response

app=FastAPI()


class CustomORJSONResponse(Response):
    media_type="applicatio/json"

    def render(self, content: Any) -> bytes:
        assert orjson is not None, "orjson must be installed"
        return orjson.dumps(content,option=orjson.OPT_INDENT_2)


@app.get("/",response_class=CustomORJSONResponse)
async def main():
    return {"message":"Hello World"}



# Default response class

# When creating a FastAPI class instance or an APIRouter you can specify which response class to use by default.

# In the example below, FastAPI will use HTMLResponse by default, in all path operations, instead of JSON.

from fastapi import FastAPI

from fastapi.responses import HTMLResponse

app=FastAPI(default_response_class=HTMLResponse)

@app.get("/items/")
async def read_items():
    return "<h1>Items</h1><p>This is a list of items.</p>"