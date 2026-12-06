from fastapi import FastAPI
import requests

urlname = "https://catfact.ninja/fact"

response = requests.get(urlname)
print(response.json())

my_api = FastAPI()

@my_api.get("/book")
def my_function():
    return {"red":3}

@my_api.get("/wembanyama")
def my_function():
    return {"blue":17}

@my_api.post("/endpoint")
def my_function(entry):
    return {f"status":True, "entry":entry}

@my_api.put("/endpoint")
def my_function(entry):
    return {f"status":True, "entry":entry}

import uvicorn
uvicorn.run(my_api, host="0.0.0.0", port=8001)
