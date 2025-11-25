from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from .. import models

router = APIRouter(prefix="/tracking", tags=["Tracking"])

@router.get("/biospecimen/{biospecimen_id}")
def track_biospecimen_flow(biospecimen_id: str, db: Session = Depends(get_db)):
    bio = db.query(models.Biospecimen).filter_by(id=biospecimen_id).first()
    if not bio:
        raise HTTPException(status_code=404, detail="Biospecimen not found")

    lines = (
        db.query(models.OrderLine)
        .options(joinedload(models.OrderLine.order).joinedload(models.Order.account))
        .filter(models.OrderLine.biospecimen_id == biospecimen_id)
        .all()
    )

    results = []
    for line in lines:
        order = line.order
        shipments = order.shipments
        shipments_data = [
            {
                "shipment_id": s.id,
                "shipped_at": s.shipped_at,
                "tracking_number": s.tracking_number,
                "courier": s.courier,
                "status": s.status,
                "ship_to": s.ship_to,
            }
            for s in shipments
        ]
        results.append(
            {
                "order_id": order.id,
                "account_name": order.account.name if order.account else None,
                "purchase_order": order.purchase_order,
                "status": order.status,
                "line_id": line.id,
                "description": line.description,
                "quantity_units": line.quantity_units,
                "shipments": shipments_data,
            }
        )

    return {
        "biospecimen_id": biospecimen_id,
        "lot_number": bio.lot_number,
        "disease_state": bio.disease_state,
        "status": bio.status,
        "orders": results,
    }
