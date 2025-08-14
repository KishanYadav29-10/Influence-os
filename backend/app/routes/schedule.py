from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime, timezone
from ..database import SessionLocal
from .. import models
from ..services.linkedin_service import post_to_linkedin
from threading import Thread
import time

router = APIRouter()

class ScheduleInput(BaseModel):
    post_id: int
    scheduled_at: datetime  # ISO timestamp

@router.post("/add")
def schedule_post(data: ScheduleInput):
    db = SessionLocal()
    post = db.query(models.Post).filter(models.Post.id == data.post_id).first()
    if not post:
        db.close()
        raise HTTPException(status_code=404, detail="Post not found")

    sched = models.ScheduledPost(post_id=post.id, scheduled_at=data.scheduled_at.replace(tzinfo=timezone.utc))
    db.add(sched)
    db.commit()
    db.refresh(sched)
    db.close()
    return {"status": "scheduled", "schedule_id": sched.id}

@router.post("/run-due-now")
def run_due_now():
    """
    Simple polling runner. In production, replace with APScheduler/Celery/Cloud cron.
    """
    db = SessionLocal()
    now = datetime.now(timezone.utc)
    due = db.query(models.ScheduledPost).filter(
        models.ScheduledPost.scheduled_at <= now,
        models.ScheduledPost.status == "pending"
    ).all()

    results = []
    for item in due:
        post = db.query(models.Post).filter(models.Post.id == item.post_id).first()
        ok, info = post_to_linkedin(post.content)
        if ok:
            item.status = "posted"
            post.status = "published"
            db.commit()
            results.append({"schedule_id": item.id, "result": "posted"})
        else:
            item.status = "failed"
            db.commit()
            results.append({"schedule_id": item.id, "result": f"failed: {info}"})
    db.close()
    return {"status": "done", "results": results}

@router.post("/start-poller")
def start_background_poller(interval_seconds: int = 30):
    """
    Very simple background thread to check for due posts.
    Use only for local dev.
    """
    def poll():
        while True:
            try:
                run_due_now()
                time.sleep(interval_seconds)
            except Exception:
                time.sleep(interval_seconds)

    t = Thread(target=poll, daemon=True)
    t.start()
    return {"status": "poller_started", "interval_seconds": interval_seconds}
