from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import profile, content, schedule
from .database import init_db

app = FastAPI(title="Influence OS API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten for prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(profile.router, prefix="/profile", tags=["Profile"])
app.include_router(content.router, prefix="/content", tags=["Content"])
app.include_router(schedule.router, prefix="/schedule", tags=["Schedule"])

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/")
def root():
    return {"message": "Influence OS API is running"}
