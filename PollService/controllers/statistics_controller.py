from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from services import statistics_service


router = APIRouter(
    prefix="/statistics",
    tags=["Statistics"]
)


@router.get("/question/{question_id}/options")
def get_answers_count_by_option(
    question_id: int,
    db: Session = Depends(get_db)
):
    return statistics_service.get_answers_count_by_option(
        db, question_id
    )


@router.get("/question/{question_id}/total")
def get_total_answers_by_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    return statistics_service.get_total_answers_by_question(
        db, question_id
    )


@router.get("/user/{user_id}/answers")
def get_user_answers(
    user_id: int,
    db: Session = Depends(get_db)
):
    return statistics_service.get_user_answers(db, user_id)


@router.get("/user/{user_id}/total-questions")
def get_total_answered_questions_by_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    return statistics_service.get_total_answered_questions_by_user(
        db, user_id
    )


@router.get("/questions")
def get_all_questions_with_statistics(
    db: Session = Depends(get_db)
):
    return statistics_service.get_all_questions_with_statistics(db)