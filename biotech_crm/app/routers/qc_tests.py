from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/qc", tags=["QC Tests"])

@router.post("/", response_model=schemas.QCTest)
def create_qc_test(test: schemas.QCTestCreate, db: Session = Depends(get_db)):
    db_obj = models.QCTest(**test.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

@router.get("/", response_model=List[schemas.QCTest])
def list_qc_tests(db: Session = Depends(get_db)):
    return db.query(models.QCTest).all()
