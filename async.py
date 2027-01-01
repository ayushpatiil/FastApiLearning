import time 
from fastapi import FastAPI


import asyncio

app =FastAPI()

@app.get("/")
async def home():
    await asyncio.sleep(3)
    return{
        "message":"Async API"
    }
    




    
# async def task():
#     await asyncio.sleep(3)
#     return "Done"

