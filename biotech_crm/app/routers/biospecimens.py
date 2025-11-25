from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/biospecimens", tags=["Biospecimens"])

@router.post("/", response_model=schemas.Biospecimen)
def create_biospecimen(bio: schemas.BiospecimenCreate, db: Session = Depends(get_db)):
    db_obj = models.Biospecimen(**bio.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

@router.get("/", response_model=List[schemas.Biospecimen])
def list_biospecimens(db: Session = Depends(get_db)):
    return db.query(models.Biospecimen).all()
