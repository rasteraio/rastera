from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.post("/", response_model=schemas.AnalysisJob)
def create_job(job: schemas.AnalysisJobCreate, db: Session = Depends(get_db)):
    db_job = models.AnalysisJob(
        project_id=job.project_id,
        template=job.template,
        status="PENDING",
        result="Placeholder result - real GeoAI goes here later",
    )
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job


@router.get("/by-project/{project_id}", response_model=List[schemas.AnalysisJob])
def list_jobs(project_id: int, db: Session = Depends(get_db)):
    return (
        db.query(models.AnalysisJob)
        .filter(models.AnalysisJob.project_id == project_id)
        .order_by(models.AnalysisJob.created_at.desc())
        .all()
    )

