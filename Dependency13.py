#Depends() is a built in method.
#token Header mai bhejte hai 

from fastapi import FastAPI, Depends , Header,HTTPException


app = FastAPI()

# def common_logic():
#     return{
#         "message":"Common Logic Executed"
#     }

# @app.get("/home")
# def home(data= Depends(common_logic)):
#     return data

#Reusable Logic

# def get_current_user():
#     return{
#         "user":"Mohit"
#     }

# @app.get("/profile")
# def profile(user = Depends(get_current_user)):
#     return user

# @app.get("/dashnoard")
# def dashboard(user = Depends(get_current_user)):
#     return user


def verify_token(token: str = Header(None)):
    if token !="mysecrettoke":
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )
    return{
        "user":"Authorized User"
    }

@app.get("/secure-data")
def secure_data(user= Depends(verify_token)):
    return{
        "message":"Secure Data Accessed",
        "user":user
    }