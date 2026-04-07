# uvicorn main:app --reload
from fastapi import FastAPI
from processor import generate_vapid_content
from pydantic import BaseModel

app = FastAPI(title="Ghost Engine API")

class PostResponse(BaseModel):
    caption:str
    image_url:str

@app.get("/generate/{topic}", response_model=PostResponse)
async def create_post(topic: str):
    content = generate_vapid_content(topic)
    return content