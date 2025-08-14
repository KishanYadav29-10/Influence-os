from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime, timezone

Base = declarative_base()

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String(32), default="linkedin")
    content = Column(Text, nullable=False)
    status = Column(String(32), default="draft")  # draft|scheduled|published|failed
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class ScheduledPost(Base):
    __tablename__ = "scheduled_posts"
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    scheduled_at = Column(DateTime, nullable=False)
    status = Column(String(32), default="pending")  # pending|posted|failed
    post = relationship("Post")
