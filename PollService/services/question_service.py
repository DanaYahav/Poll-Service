from fastapi import HTTPException
from sqlalchemy.orm import Session

from repositories import question_repository
from repositories import answer_repository
from schemas.question_schema import QuestionCreate


def create_question(db: Session, question: QuestionCreate):
    return question_repository.create_question(db, question)


def get_all_questions(db: Session):
    return question_repository.get_all_questions(db)


def get_question_by_id(db: Session, question_id: int):
    question = question_repository.get_question_by_id(db, question_id)

    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    return question


def update_question(db: Session, question_id: int, question_data: dict):
    question = get_question_by_id(db, question_id)

    answers = answer_repository.get_answers_by_question(db, question_id)

    if answers:
        raise HTTPException(
            status_code=400,
            detail="Cannot update a question that already has answers"
        )

    return question_repository.update_question(db, question, question_data)


def delete_question(db: Session, question_id: int):
    question = get_question_by_id(db, question_id)

    answer_repository.delete_answers_by_question(db, question_id)

    return question_repository.delete_question(db, question)