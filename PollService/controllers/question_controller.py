from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from schemas.question_schema import QuestionCreate, QuestionResponse
from services import question_service


router = APIRouter(
    prefix="/questions",
    tags=["Questions"]
)


@router.post("/", response_model=QuestionResponse, status_code=201)
def create_question(question: QuestionCreate, db: Session = Depends(get_db)):
    return question_service.create_question(db, question)


@router.get("/", response_model=list[QuestionResponse])
def get_all_questions(db: Session = Depends(get_db)):
    return question_service.get_all_questions(db)


@router.get("/{question_id}", response_model=QuestionResponse)
def get_question_by_id(question_id: int, db: Session = Depends(get_db)):
    return question_service.get_question_by_id(db, question_id)


@router.put("/{question_id}", response_model=QuestionResponse)
def update_question(question_id: int, question: QuestionCreate, db: Session = Depends(get_db)):
    return question_service.update_question(
        db, question_id, question.model_dump()
    )


@router.delete("/{question_id}")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    question_service.delete_question(db, question_id)
    return {"message": "Question deleted successfully"}