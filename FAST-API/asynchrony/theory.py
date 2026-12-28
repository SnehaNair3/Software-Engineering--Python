from random import randint
import time
import asyncio


def randn():
    time.sleep(3)
    return randint(1,10)

print(randn())
