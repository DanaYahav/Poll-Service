from sqlalchemy.orm import Session
from sqlalchemy import func

from models.answer import Answer
from models.question import Question


def get_answers_count_by_option(db: Session, question_id: int):

    results = db.query(
        Answer.selected_option,
        func.count(Answer.id)
    ).filter(
        Answer.question_id == question_id
    ).group_by(
        Answer.selected_option
    ).all()

    counts = {
        1: 0,
        2: 0,
        3: 0,
        4: 0
    }

    for option, count in results:
        counts[option] = count

    return counts

def get_total_answers_by_question(db: Session, question_id: int):

    return db.query(
        func.count(Answer.id)
    ).filter(
        Answer.question_id == question_id
    ).scalar()

def get_user_answers(db: Session, user_id: int):

    return db.query(Answer).filter(
        Answer.user_id == user_id
    ).all()

def get_total_answered_questions_by_user(db: Session, user_id: int):

    return db.query(
        func.count(func.distinct(Answer.question_id))
    ).filter(
        Answer.user_id == user_id
    ).scalar()



def get_all_questions_with_statistics(db: Session):

    questions = db.query(Question).all()

    results = []

    for question in questions:

        option_counts = get_answers_count_by_option(
            db, question.id
        )

        question_data = {
            "question_id": question.id,
            "question_text": question.question_text,
            "options": {
                "option_1": {
                    "text": question.option_1,
                    "count": option_counts[1]
                },
                "option_2": {
                    "text": question.option_2,
                    "count": option_counts[2]
                },
                "option_3": {
                    "text": question.option_3,
                    "count": option_counts[3]
                },
                "option_4": {
                    "text": question.option_4,
                    "count": option_counts[4]
                }
            }
        }

        results.append(question_data)

    return results