from typing import List
from datetime import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/shipments", tags=["Shipments"])

@router.post("/", response_model=schemas.Shipment)
def create_shipment(shipment: schemas.ShipmentCreate, db: Session = Depends(get_db)):
    data = shipment.dict()
    if data.get("status") == "shipped" and not data.get("shipped_at"):
        data["shipped_at"] = datetime.utcnow()
    db_obj = models.Shipment(**data)
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

@router.get("/", response_model=List[schemas.Shipment])
def list_shipments(db: Session = Depends(get_db)):
    return db.query(models.Shipment).all()
