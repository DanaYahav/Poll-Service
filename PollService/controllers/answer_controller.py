from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from database.database import get_db
from schemas.answer_schema import AnswerCreate, AnswerResponse
from services import answer_service


router = APIRouter(
    prefix="/answers",
    tags=["Answers"]
)


@router.post("/", response_model=AnswerResponse, status_code=201)
def create_answer(answer: AnswerCreate, db: Session = Depends(get_db)):
    return answer_service.create_answer(db, answer)


@router.get("/user/{user_id}", response_model=list[AnswerResponse])
def get_answers_by_user(user_id: int, db: Session = Depends(get_db)):
    return answer_service.get_answers_by_user(db, user_id)


@router.put("/{answer_id}", response_model=AnswerResponse)
def update_answer(
    answer_id: int,
    selected_option: int = Query(..., ge=1, le=4),
    db: Session = Depends(get_db)
):
    return answer_service.update_answer(db, answer_id, selected_option)

@router.delete("/{answer_id}")
def delete_answer(answer_id: int, db: Session = Depends(get_db)):
    answer_service.delete_answer(db, answer_id)
    return {"message": "Answer deleted successfully"}

@router.delete("/user/{user_id}")
def delete_answers_by_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    return answer_service.delete_answers_by_user(db, user_id)