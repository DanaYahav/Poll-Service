from sqlalchemy.orm import Session
from models.question import Question
from schemas.question_schema import QuestionCreate


def create_question(db: Session, question: QuestionCreate):
    db_question = Question(**question.model_dump())

    db.add(db_question)
    db.commit()
    db.refresh(db_question)

    return db_question


def get_all_questions(db: Session):
    return db.query(Question).all()


def get_question_by_id(db: Session, question_id: int):
    return db.query(Question).filter(Question.id == question_id).first()


def update_question(db: Session, db_question: Question, question_data: dict):
    for key, value in question_data.items():
        setattr(db_question, key, value)

    db.commit()
    db.refresh(db_question)

    return db_question


def delete_question(db: Session, db_question: Question):
    db.delete(db_question)
    db.commit()

    return db_question