#Middleware is a function that runs between the incoming request and the 
#outgoing response. It can inspect or modify requests and responses before they reach the client.


from fastapi import FastAPI, Request
import time

app = FastAPI()

# @app.middleware("http")
# async def my_middleware(request:Request,call_next  ):
#     print("req recived")

#     response =await call_next(request)

#     print("Response Sent")

#     return response


@app.middleware("http")
async def log_middleware(request: Request, call_next):
    start_time = time.time()

    responce = await call_next(request)

    process_time = time.time() - start_time

    print(f"Path:{request.url.path} | Time:{process_time}")

    return responce