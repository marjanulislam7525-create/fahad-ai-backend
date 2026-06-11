import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import replicate
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Fahad.ai Core Engine")

# ওয়েবসাইট কানেক্ট করার পারমিশন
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
def home():
    return {"message": "Fahad.ai Engine is Active!"}

@app.post("/generate-image/")
async def generate_image(request: ImageRequest):
    if not os.getenv("REPLICATE_API_TOKEN"):
        raise HTTPException(status_code=500, detail="Token missing!")

    try:
        # পৃথিবীর সবচেয়ে ফাস্ট ইমেজ মডেল Flux Schnell
        output = replicate.run(
            "black-forest-labs/flux-schnell",
            input={
                "prompt": request.prompt,
                "aspect_ratio": request.aspect_ratio,
                "output_format": "webp",
                "num_outputs": 1
            }
        )
        if output and len(output) > 0:
            return {"status": "success", "image_url": output[0]}
        else:
            raise HTTPException(status_code=500, detail="Failed")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
fastapi
uvicorn
replicate
python-dotenv
