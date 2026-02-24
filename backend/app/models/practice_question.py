from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base


class PracticeQuestion(Base):
    __tablename__ = "practice_questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    slide_summary_id: Mapped[int] = mapped_column(ForeignKey("slide_summaries.id", ondelete="CASCADE"), nullable=False)
    difficulty: Mapped[str] = mapped_column(String(20), nullable=False)
    question: Mapped[str] = mapped_column(Text, nullable=False)

    slide_summary = relationship("SlideSummary", back_populates="practice_questions")
