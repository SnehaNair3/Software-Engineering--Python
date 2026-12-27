# If we are using third-perty libraraies that tell us to call then with await, like : 
# results= await some_library()
# The declare the path operation functions with async def :

# @app.get("/")
# async def read_results():
#     results= await some_library()
#     return results

# NOTE : We can onlyy use await inside of functions created with async def.

# If you are using a third party library that communicates with something (a database, an API, the file system, etc.) and doesn't have support for using await, (this is currently the case for most database libraries), then declare your path operation functions as normally, with just def.

# If your application (somehow) doesn't have to communicate with anything else and wait for it to respond, use async def, even if you don't need to use await inside.


# Technical Details

    