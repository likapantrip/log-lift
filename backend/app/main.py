from fastapi import FastAPI

from app.api.goals import router as goals_router
from app.api.learning_logs import router as learning_logs_router

app = FastAPI(title="LogLift API")

app.include_router(goals_router)
app.include_router(learning_logs_router)
