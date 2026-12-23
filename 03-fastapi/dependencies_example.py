from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()

def get_current_user(x_user: str | None = Header(default=None)):
    if not x_user:
        raise HTTPException(status_code=401, detail="X-User header required")
    return {"username": x_user}

@app.get("/me")
def read_me(user=Depends(get_current_user)):
    return user
