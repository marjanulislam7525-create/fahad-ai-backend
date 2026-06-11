import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import replicate
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ImageRequest(BaseModel):
    prompt: str
    aspect_ratio: str = "1:1"

@app.get("/")
def read_root():
    return {"message": "Fahad AI Backend is Running Successfully!"}

@app.post("/generate-image/")
async def generate_image(request: ImageRequest):
    token = os.getenv("REPLICATE_API_TOKEN")
    if not token:
        raise HTTPException(status_code=500, detail="Replicate Token Missing")
    try:
        output = replicate.run(
            "black-forest-labs/flux-schnell",
            input={"prompt": request.prompt, "aspect_ratio": request.aspect_ratio}
        )
        if output:
            return {"status": "success", "image_url": output[0]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
