from pydantic import BaseModel, Field


class PracticeQuestionOut(BaseModel):
    difficulty: str
    question: str


class SlideSummaryOut(BaseModel):
    slide_number: int
    subtopic: str
    clean_explanation: str
    key_formulas: list[str] = Field(default_factory=list)
    key_definitions: list[str] = Field(default_factory=list)
    practice_questions: list[PracticeQuestionOut] = Field(default_factory=list)


class LectureOut(BaseModel):
    id: int
    file_name: str
    status: str
    error_message: str | None = None
    summaries: list[SlideSummaryOut] = Field(default_factory=list)
