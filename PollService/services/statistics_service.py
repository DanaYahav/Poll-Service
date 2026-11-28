from fastapi import HTTPException
from sqlalchemy.orm import Session

from repositories import statistics_repository
from repositories import question_repository


def get_answers_count_by_option(db: Session, question_id: int):
    question = question_repository.get_question_by_id(db, question_id)

    if not question:
        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    return statistics_repository.get_answers_count_by_option(
        db, question_id
    )


def get_total_answers_by_question(db: Session, question_id: int):
    question = question_repository.get_question_by_id(db, question_id)

    if not question:
        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    return statistics_repository.get_total_answers_by_question(
        db, question_id
    )


def get_user_answers(db: Session, user_id: int):
    return statistics_repository.get_user_answers(db, user_id)


def get_total_answered_questions_by_user(db: Session, user_id: int):
    return statistics_repository.get_total_answered_questions_by_user(
        db, user_id
    )


def get_all_questions_with_statistics(db: Session):
    return statistics_repository.get_all_questions_with_statistics(db)