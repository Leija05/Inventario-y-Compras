from datetime import datetime
from io import BytesIO

from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from sqlalchemy.orm import Session
import pandas as pd

from backend.database.session import get_db
from backend.routers.deps import get_current_user
from backend.services.report_service import (
    active_alerts,
    costs_summary,
    dashboard_metrics,
    inventory_movements,
    recipe_profitability,
)

router = APIRouter(prefix="/api/reports", tags=["Reportes"])


@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db), _=Depends(get_current_user)):
    data = dashboard_metrics(db)
    data["alertas"] = active_alerts(db)
    return data


@router.get("/costs")
def cost_report(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return costs_summary(db)


@router.get("/profitability")
def profitability(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return recipe_profitability(db)


@router.get("/movements")
def movements(
    desde: str | None = Query(default=None),
    hasta: str | None = Query(default=None),
    db: Session = Depends(get_db),
    _: dict = Depends(get_current_user),
):
    d_from = datetime.fromisoformat(desde) if desde else None
    d_to = datetime.fromisoformat(hasta) if hasta else None
    data = inventory_movements(db, d_from, d_to)
    return [
        {
            "id": m.id,
            "ingrediente_id": m.ingrediente_id,
            "tipo": m.tipo,
            "cantidad": m.cantidad,
            "referencia": m.referencia,
            "fecha": m.fecha,
        }
        for m in data
    ]


@router.get("/movements.xlsx")
def export_movements_excel(db: Session = Depends(get_db), _=Depends(get_current_user)):
    data = inventory_movements(db)
    rows = [
        {
            "id": m.id,
            "ingrediente_id": m.ingrediente_id,
            "tipo": m.tipo,
            "cantidad": m.cantidad,
            "referencia": m.referencia,
            "fecha": m.fecha,
        }
        for m in data
    ]
    df = pd.DataFrame(rows)
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Movimientos")
    buffer.seek(0)
    return StreamingResponse(
        buffer,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=movimientos.xlsx"},
    )


@router.get("/dashboard.pdf")
def export_dashboard_pdf(db: Session = Depends(get_db), _=Depends(get_current_user)):
    data = dashboard_metrics(db)
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    pdf.drawString(50, 760, "Reporte Dashboard")
    y = 730
    for key, value in data.items():
        pdf.drawString(50, y, f"{key}: {value}")
        y -= 20
    pdf.save()
    buffer.seek(0)
    return StreamingResponse(buffer, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=dashboard.pdf"})
