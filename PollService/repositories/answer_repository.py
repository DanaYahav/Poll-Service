from sqlalchemy.orm import Session
from models.answer import Answer
from schemas.answer_schema import AnswerCreate


def create_answer(db: Session, answer: AnswerCreate):
    db_answer = Answer(**answer.model_dump())

    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)

    return db_answer


def get_answer_by_id(db: Session, answer_id: int):
    return db.query(Answer).filter(Answer.id == answer_id).first()


def get_answers_by_question(db: Session, question_id: int):
    return db.query(Answer).filter(
        Answer.question_id == question_id
    ).all()


def get_answers_by_user(db: Session, user_id: int):
    return db.query(Answer).filter(
        Answer.user_id == user_id
    ).all()


def get_user_answer_for_question(db: Session, user_id: int, question_id: int):
    return db.query(Answer).filter(
        Answer.user_id == user_id,
        Answer.question_id == question_id
    ).first()


def update_answer(db: Session, db_answer: Answer, selected_option: int):
    db_answer.selected_option = selected_option

    db.commit()
    db.refresh(db_answer)

    return db_answer


def delete_answer(db: Session, db_answer: Answer):
    db.delete(db_answer)
    db.commit()

    return db_answer


def delete_answers_by_question(db: Session, question_id: int):
    db.query(Answer).filter(
        Answer.question_id == question_id
    ).delete()

    db.commit()


def delete_answers_by_user(db: Session, user_id: int):
    db.query(Answer).filter(
        Answer.user_id == user_id
    ).delete()

    db.commit()