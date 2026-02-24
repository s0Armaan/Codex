import os
import uuid
import logging
from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.config import get_settings
from app.db.session import get_db, AsyncSessionLocal
from app.models import UploadedLecture, SlideSummary
from app.schemas.study import LectureOut, SlideSummaryOut, PracticeQuestionOut
from app.services.study_service import StudyAutomationService

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/study", tags=["study-automation"])
settings = get_settings()
service = StudyAutomationService()


@router.post("/upload", response_model=LectureOut)
async def upload_lecture(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF uploads are supported.")

    os.makedirs(settings.upload_dir, exist_ok=True)
    safe_name = f"{uuid.uuid4()}-{file.filename}"
    file_path = os.path.join(settings.upload_dir, safe_name)

    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    lecture = UploadedLecture(file_name=file.filename, file_path=file_path, status="uploaded")
    db.add(lecture)
    await db.commit()
    await db.refresh(lecture)

    return LectureOut(id=lecture.id, file_name=lecture.file_name, status=lecture.status, summaries=[])


@router.post("/{lecture_id}/process")
async def process_lecture(lecture_id: int, background_tasks: BackgroundTasks, db: AsyncSession = Depends(get_db)):
    lecture = await db.get(UploadedLecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")

    async def _runner():
        async with AsyncSessionLocal() as session:
            await service.process_lecture(session, lecture_id)

    background_tasks.add_task(_runner)
    return {"message": "Processing started", "lecture_id": lecture_id}


@router.get("/{lecture_id}", response_model=LectureOut)
async def get_lecture(lecture_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(UploadedLecture)
        .options(
            selectinload(UploadedLecture.slide_summaries).selectinload(SlideSummary.practice_questions)
        )
        .where(UploadedLecture.id == lecture_id)
    )
    lecture = result.scalar_one_or_none()

    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")

    summaries = []
    for s in sorted(lecture.slide_summaries, key=lambda x: x.slide_number):
        summaries.append(
            SlideSummaryOut(
                slide_number=s.slide_number,
                subtopic=s.subtopic,
                clean_explanation=s.clean_explanation,
                key_formulas=s.key_formulas,
                key_definitions=s.key_definitions,
                practice_questions=[
                    PracticeQuestionOut(difficulty=q.difficulty, question=q.question)
                    for q in s.practice_questions
                ],
            )
        )

    return LectureOut(
        id=lecture.id,
        file_name=lecture.file_name,
        status=lecture.status,
        error_message=lecture.error_message,
        summaries=summaries,
    )
