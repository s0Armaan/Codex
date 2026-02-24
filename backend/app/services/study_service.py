import logging
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import UploadedLecture, SlideSummary, PracticeQuestion
from app.services.ai_client import AIService
from app.services.pdf_parser import extract_slides_text

logger = logging.getLogger(__name__)


class StudyAutomationService:
    def __init__(self):
        self.ai = AIService()

    async def process_lecture(self, db: AsyncSession, lecture_id: int) -> None:
        lecture = await db.get(UploadedLecture, lecture_id)
        if not lecture:
            logger.error("Lecture %s not found", lecture_id)
            return

        lecture.status = "processing"
        await db.commit()

        try:
            slides = extract_slides_text(lecture.file_path)
            for slide in slides:
                ai_data = await self.ai.generate_slide_content(slide["text"], slide["slide_number"])
                summary = SlideSummary(
                    lecture_id=lecture.id,
                    slide_number=slide["slide_number"],
                    subtopic=ai_data.get("subtopic", f"Slide {slide['slide_number']}"),
                    clean_explanation=ai_data.get("clean_explanation", ""),
                    key_formulas=ai_data.get("key_formulas", []),
                    key_definitions=ai_data.get("key_definitions", []),
                )
                db.add(summary)
                await db.flush()

                for question in ai_data.get("practice_questions", []):
                    db.add(
                        PracticeQuestion(
                            slide_summary_id=summary.id,
                            difficulty=question.get("difficulty", "easy"),
                            question=question.get("question", ""),
                        )
                    )

            lecture.status = "completed"
            await db.commit()
        except Exception as exc:
            logger.exception("Failed lecture processing: %s", exc)
            lecture.status = "failed"
            lecture.error_message = str(exc)
            await db.commit()

    async def get_lecture_with_summaries(self, db: AsyncSession, lecture_id: int):
        result = await db.execute(
            select(UploadedLecture)
            .where(UploadedLecture.id == lecture_id)
        )
        return result.scalar_one_or_none()
