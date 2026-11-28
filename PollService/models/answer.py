from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from database.database import Base


class Answer(Base):
    __tablename__ = "answers"

    __table_args__ = (
        UniqueConstraint("user_id", "question_id", name="unique_user_question"),
    )

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    user_id = Column(Integer, nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)

    selected_option = Column(Integer, nullable=False)