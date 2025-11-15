import os
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db

UPLOAD_ROOT = os.getenv("UPLOAD_ROOT", "./uploads")
os.makedirs(UPLOAD_ROOT, exist_ok=True)

router = APIRouter(prefix="/datasets", tags=["datasets"])


@router.post("/", response_model=schemas.Dataset)
async def upload_dataset(
    project_id: int = Form(...),
    name: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    dest_path = os.path.join(UPLOAD_ROOT, file.filename)
    content = await file.read()
    with open(dest_path, "wb") as f:
        f.write(content)

    ds = models.Dataset(
        project_id=project_id,
        name=name,
        file_path=dest_path,
    )
    db.add(ds)
    db.commit()
    db.refresh(ds)
    return ds


@router.get("/by-project/{project_id}", response_model=List[schemas.Dataset])
def list_datasets(project_id: int, db: Session = Depends(get_db)):
    return (
        db.query(models.Dataset)
        .filter(models.Dataset.project_id == project_id)
        .order_by(models.Dataset.created_at.desc())
        .all()
    )

