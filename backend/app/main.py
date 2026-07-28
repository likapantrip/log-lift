from fastapi import FastAPI

from app.api.goals import router as goals_router

app = FastAPI(title="LogLift API")

app.include_router(goals_router)
