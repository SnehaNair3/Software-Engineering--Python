

from fastapi import FastAPI, Depends

app=FastAPI()

def get_database():
    return "Connected to database."


@app.get("/users")
def get_users(db=Depends(get_database)):

    return {
        "database":db,
        "users": ["Sneha","Rahul"]
    }

print(get_users())
