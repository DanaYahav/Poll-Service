from fastapi import FastAPI

from database.database import Base, engine

# Import models
from models.question import Question
from models.answer import Answer

# Import controllers
from controllers.question_controller import router as question_router
from controllers.answer_controller import router as answer_router
from controllers.statistics_controller import router as statistics_router

app = FastAPI(
    title="Poll System - Poll Service",
    description="API for managing polls and answers",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(question_router)
app.include_router(answer_router)
app.include_router(statistics_router)

@app.get("/")
def home():
    return {"message": "Poll Service is running!"}