# uvicorn main:app --reload
from fastapi import FastAPI, HTTPException
from processor import generate_vapid_content
#from database import can_post
from pydantic import BaseModel

app = FastAPI(title="Ghost Engine API")

class PostResponse(BaseModel):
    caption:str
    image_url:str

@app.get("/generate/{topic}", response_model=PostResponse)
async def create_post(topic: str):
    # if not can_post():
    #     raise HTTPException(
    #         status_code=429,
    #         detail="Wait an hour for cooldown."
    #     )

    content = generate_vapid_content(topic)
    return content