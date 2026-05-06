from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.post("", response_model=schemas.ProfileRead)
def create_profile(profile: schemas.ProfileCreate, db: Session = Depends(get_db)):
    db_profile = models.Profile(**profile.model_dump())

    db.add(db_profile)
    db.commit()
    db.refresh(db_profile)

    return db_profile


@router.get("", response_model=list[schemas.ProfileRead])
def get_profiles(db: Session = Depends(get_db)):
    return db.query(models.Profile).all()


@router.post("/{profile_id}/skills", response_model=schemas.SkillRead)
def add_skill(
    profile_id: int,
    skill: schemas.SkillCreate,
    db: Session = Depends(get_db),
):
    profile = db.query(models.Profile).filter(models.Profile.id == profile_id).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    db_skill = models.Skill(
        profile_id=profile_id,
        **skill.model_dump(),
    )

    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)

    return db_skill
