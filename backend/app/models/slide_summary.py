from sqlalchemy import ForeignKey, Integer, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base


class SlideSummary(Base):
    __tablename__ = "slide_summaries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    lecture_id: Mapped[int] = mapped_column(ForeignKey("uploaded_lectures.id", ondelete="CASCADE"), nullable=False)
    slide_number: Mapped[int] = mapped_column(Integer, nullable=False)
    subtopic: Mapped[str] = mapped_column(Text, nullable=False)
    clean_explanation: Mapped[str] = mapped_column(Text, nullable=False)
    key_formulas: Mapped[list] = mapped_column(JSONB, default=list)
    key_definitions: Mapped[list] = mapped_column(JSONB, default=list)

    lecture = relationship("UploadedLecture", back_populates="slide_summaries")
    practice_questions = relationship("PracticeQuestion", back_populates="slide_summary", cascade="all, delete-orphan")
