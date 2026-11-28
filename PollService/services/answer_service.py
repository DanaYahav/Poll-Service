import httpx

from fastapi import HTTPException
from sqlalchemy.orm import Session

from repositories import answer_repository
from repositories import question_repository
from schemas.answer_schema import AnswerCreate


USER_SERVICE_URL = "http://127.0.0.1:8000"


def verify_user_is_registered(user_id: int):
    try:
        response = httpx.get(
            f"{USER_SERVICE_URL}/users/{user_id}",
            timeout=5
        )
    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="User Service is unavailable"
        )

    if response.status_code == 404:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=503,
            detail="Could not verify user"
        )

    user = response.json()

    if not user["is_registered"]:
        raise HTTPException(
            status_code=403,
            detail="User is not registered"
        )


def create_answer(db: Session, answer: AnswerCreate):
    question = question_repository.get_question_by_id(
        db, answer.question_id
    )

    if not question:
        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    verify_user_is_registered(answer.user_id)

    existing_answer = answer_repository.get_user_answer_for_question(
        db, answer.user_id, answer.question_id
    )

    if existing_answer:
        raise HTTPException(
            status_code=400,
            detail="User has already answered this question"
        )

    return answer_repository.create_answer(db, answer)


def get_answers_by_user(db: Session, user_id: int):
    return answer_repository.get_answers_by_user(db, user_id)


def update_answer(db: Session, answer_id: int, selected_option: int):
    answer = answer_repository.get_answer_by_id(db, answer_id)

    if not answer:
        raise HTTPException(
            status_code=404,
            detail="Answer not found"
        )

    verify_user_is_registered(answer.user_id)

    return answer_repository.update_answer(
        db, answer, selected_option
    )


def delete_answer(db: Session, answer_id: int):
    answer = answer_repository.get_answer_by_id(db, answer_id)

    if not answer:
        raise HTTPException(
            status_code=404,
            detail="Answer not found"
        )

    return answer_repository.delete_answer(db, answer)

def delete_answers_by_user(db: Session, user_id: int):
    answer_repository.delete_answers_by_user(db, user_id)

    return {
        "message": "All user answers deleted successfully"
    }