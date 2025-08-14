from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class ProfileInput(BaseModel):
    headline: str | None = None
    summary: str | None = None
    skills: list[str] | None = None
    industry: str | None = None
    role: str | None = None

@router.post("/analyze")
def analyze_profile(payload: ProfileInput):
    # Placeholder logic. Extend with embedding/analysis later.
    strengths = []
    if payload.skills:
        strengths.append(f"Notable skills: {', '.join(payload.skills[:5])}")
    if payload.industry:
        strengths.append(f"Operates in {payload.industry}")
    if payload.role:
        strengths.append(f"Role: {payload.role}")

    recommendations = [
        "Add 2–3 quantified achievements in About section.",
        "Pin a recent project as a Featured item.",
        "Post weekly: 1 insight, 1 story, 1 quick tip.",
    ]
    return {"status": "success", "analysis": {"strengths": strengths, "recommendations": recommendations}}
