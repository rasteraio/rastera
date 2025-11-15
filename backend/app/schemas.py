from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None


class ProjectCreate(ProjectBase):
    pass


class Project(ProjectBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


class DatasetBase(BaseModel):
    name: str


class Dataset(DatasetBase):
    id: int
    project_id: int
    file_path: str
    created_at: datetime

    class Config:
        orm_mode = True


class AnalysisJobBase(BaseModel):
    template: str


class AnalysisJobCreate(AnalysisJobBase):
    project_id: int


class AnalysisJob(AnalysisJobBase):
    id: int
    status: str
    result: Optional[str]
    project_id: int
    created_at: datetime

    class Config:
        orm_mode = True

