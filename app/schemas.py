from typing import Optional, List
from pydantic import BaseModel

"""
Schemas = API input/output shape
"""


class SkillCreate(BaseModel):
    name: str
    level: str
    evidence: Optional[str] = None


class ProfileCreate(BaseModel):
    name: str
    target_roles: Optional[str] = None
    location_preference: Optional[str] = None
    experience_summary: Optional[str] = None


class SkillRead(BaseModel):
    id: int
    name: str
    level: str
    evidence: Optional[str] = None

    class Config:
        from_attributes = True


class ProfileRead(BaseModel):
    id: int
    name: str
    target_roles: Optional[str] = None
    location_preference: Optional[str] = None
    experience_summary: Optional[str] = None
    skills: List[SkillRead] = []

    class Config:
        from_attributes = True


class JobCreate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    url: Optional[str] = None
    description: str


class JobRead(BaseModel):
    id: int
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    url: Optional[str] = None
    description: str
    status: str
    match_score: Optional[int] = None
    analysis_json: Optional[str] = None

    class Config:
        from_attributes = True


class TaskCreate(BaseModel):
    job_id: Optional[int] = None
    title: str
    type: str
    priority: str = "medium"
    due_date: Optional[str] = None


class TaskUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[str] = None


class TaskRead(BaseModel):
    id: int
    job_id: Optional[int] = None
    title: str
    type: str
    priority: str
    status: str
    due_date: Optional[str] = None

    class Config:
        from_attributes = True
