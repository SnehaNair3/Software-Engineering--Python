import time

def count():
    print('One')
    time.sleep(1)
    print("Two")
    time.sleep(1)

def main():
    for _ in range(3):
        count()

if __name__=="__main__":
    start=time.perf_counter()
    main()
    elapsed=time.perf_counter()-start
    print(f"{__file__} executed in {elapsed:0.2f} seconds.") 




# update this script to use Python’s async I/O model
import asyncio

async def count():
    print("One")
    await asyncio.sleep(1)
    print("Two")
    await asyncio.sleep(1)


async def main():
    await asyncio.gather(count(),count(),count())


if __name__=="__main__":
    import time

    start=time.perf_counter()
    asyncio.run(main())
    elapsed=time.perf_counter() -start
    print(f"{__file__} executed in {elapsed:0.2f} seconds.")        


# The async and await Keywords
# The async def syntax construct introduces either a coroutine function or an asynchronous generator.
# The async with and async for syntax constructs introduce asynchronous with statements and for loops, respectively.
# The await keyword suspends the execution of the surrounding coroutine and passes control back to the event loop.

async def g():
    result=await count()  # Pause and come back to  g()  when count() returns
    return result

# Using the async def construct, you can define a coroutine function. It may use await, return, or yield, but all of these are optional:

# await, return, or both can be used in regular coroutine functions. To call a coroutine function, you must either await it to get its result or run it directly in an event loop.

# yield used in an async def function creates an asynchronous generator. To iterate over this generator, you can use an async for loop or a comprehension.

# async def may not use yield from, which will raise a SyntaxError.

# Using await outside of an async def function also raises a SyntaxError.
#  You can only use await in the body of coroutines.

async def f(x):
    y=await count(x)   # Okay - `await` and `return` allowed in coroutines
    return y


async def g(x):
    yield x   # Okay - this is an async generator

# async def m(x):
#     yield from count(x)     # No - SyntaxError

# def n(x):
#     y=await count(x)    # No - SyntaxError (no `async def` here)
#     return y


