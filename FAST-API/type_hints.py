def get_full_name(first_name, last_name):
    full_name=first_name.title() + " " + last_name.title()
    return full_name
print(get_full_name("john","doe"))


def get_name(first_name: str, last_name: str):
    full_name=first_name.title()+" "+last_name.title()
    return full_name
print(get_name("sneha","nair"))


def get_name_age(name: str, age: int):
    name_age=name+" is this old: "+str(age)
    return name_age
print(get_name_age("Sneha",24))



# Classes as types
class Person:
    def __init__(self,name: str):
        self.name=name

def get_person_name(one_person: Person):
    return one_person.name 

person_1=Person("Neha")
print(get_person_name(person_1))  


# Pydantic
from datetime import datetime
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str = "John Doe"
    signup_ts: datetime | None=None
    friends: list[int] = []


external_data={
    "id": "123",
    "signup_ts": "2017-06-01 12:22",
    "friends": [1, "2", "3"]
} 

user=User(**external_data)
print(user)
print(user.id)



# Type Hints with Metadata Annotations
from typing import Annotated

def say_hello(name: Annotated[str, "this is a metadata"]) -> str:
    return f"Hello {name}."

print(say_hello("Neha"))