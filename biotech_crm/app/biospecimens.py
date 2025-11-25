from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/biospecimens", tags=["Biospecimens"])

@router.post("/", response_model=schemas.Biospecimen)
def create_biospecimen(bio: schemas.BiospecimenCreate, db: Session = Depends(get_db)):
    db_bio = models.Biospecimen(**bio.dict())
    db.add(db_bio)
    db.commit()
    db.refresh(db_bio)
    return db_bio

@router.get("/", response_model=list[schemas.Biospecimen])
def list_biospecimens(db: Session = Depends(get_db)):
    return db.query(models.Biospecimen).all()
