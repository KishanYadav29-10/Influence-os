from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..services.ai_service import generate_post
from ..database import SessionLocal
from .. import models

router = APIRouter()

class ContentInput(BaseModel):
    profession: str = "AI Engineer"
    industry: str = "Technology"
    tone: str = "professional"
    theme: str | None = None  # optional topic/trend
    hashtags: list[str] | None = None

@router.post("/generate")
def create_content(data: ContentInput):
    try:
        post_text = generate_post(
            profession=data.profession,
            industry=data.industry,
            tone=data.tone,
            theme=data.theme
        )
        # save as draft
        db = SessionLocal()
        post = models.Post(content=post_text, status="draft", platform="linkedin")
        db.add(post)
        db.commit()
        db.refresh(post)
        db.close()
        return {"status": "success", "post": post_text, "post_id": post.id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
