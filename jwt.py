
from fastapi import FastAPI, Depends, HTTPException, Header
from jose import jwt
from datetime import datetime, timedelta, timezone

app = FastAPI()

SECRET_KEY = "mysecret"
ALGORITHM = "HS256"


# Create token
def create_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=30)

    to_encode.update({
        "exp": expire
    })

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return token


# Login API
@app.post("/login")
def login(username: str, password: str):

    if username != "admin" or password != "1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid Username and Password"
        )

    token = create_token({
        "sub": username
    })

    return {
        "access_token": token
    }


# Verify token
def verify_token(token: str = Header(None)):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


# Secure API
@app.get("/secure")
def secure_data(user=Depends(verify_token)):

    return {
        "message": "Secure data accessed",
        "user": user
    }
