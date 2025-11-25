from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/qc", tags=["QC Tests"])

@router.post("/", response_model=schemas.QCTest)
def create_qc_test(test: schemas.QCTestCreate, db: Session = Depends(get_db)):
    db_test = models.QCTest(**test.dict())
    db.add(db_test)
    db.commit()
    db.refresh(db_test)
    return db_test

@router.get("/", response_model=list[schemas.QCTest])
def list_qc_tests(db: Session = Depends(get_db)):
    return db.query(models.QCTest).all()
