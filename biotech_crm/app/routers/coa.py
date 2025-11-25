from io import BytesIO
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from ..database import get_db
from .. import models

router = APIRouter(prefix="/coa", tags=["COA"])

@router.get("/biospecimen/{biospecimen_id}")
def generate_biospecimen_coa(biospecimen_id: str, db: Session = Depends(get_db)):
    bio = db.query(models.Biospecimen).filter_by(id=biospecimen_id).first()
    if not bio:
        raise HTTPException(status_code=404, detail="Biospecimen not found")

    qc_tests = db.query(models.QCTest).filter_by(biospecimen_id=biospecimen_id).all()

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 50
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, y, "Certificate of Analysis")
    y -= 30

    p.setFont("Helvetica", 11)
    p.drawString(50, y, f"Lot Number: {bio.lot_number}")
    y -= 15
    p.drawString(50, y, f"Disease State: {bio.disease_state or 'N/A'}")
    y -= 15
    p.drawString(50, y, f"Product Type: {bio.product_type or 'N/A'}")
    y -= 15
    p.drawString(50, y, f"Volume (mL): {bio.volume_ml}")
    y -= 25

    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y, "QC Results:")
    y -= 20
    p.setFont("Helvetica", 10)

    if not qc_tests:
        p.drawString(60, y, "No QC tests recorded.")
    else:
        for test in qc_tests:
            line = f"{test.test_name} ({test.method or ''}): {test.result_value} {test.result_unit or ''} - "
            line += "PASS" if test.passed else "FAIL"
            p.drawString(60, y, line)
            y -= 15
            if y < 80:
                p.showPage()
                y = height - 50

    p.showPage()
    p.save()
    buffer.seek(0)

    filename = f"COA_{bio.lot_number}.pdf"
    return StreamingResponse(
        buffer,
        media_type="application/pdf",
        headers={"Content-Disposition": f'inline; filename="{filename}"'},
    )
