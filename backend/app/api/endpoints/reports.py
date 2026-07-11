from fastapi import APIRouter, Response
from fastapi.responses import StreamingResponse
import io
import csv
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from app.database.connection import db_service

router = APIRouter()

@router.get("/export/csv")
async def export_csv():
    policies = await db_service.find("policies")
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Title", "Version", "Owner", "Review Date"])
    
    for p in policies:
        meta = p.get("metadata", {})
        writer.writerow([
            meta.get("title", "Untitled"),
            meta.get("version", "1.0"),
            meta.get("owner", "Unknown"),
            meta.get("review_date", "")
        ])
        
    response = Response(content=output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=policies_report.csv"
    response.headers["Content-Type"] = "text/csv"
    return response

@router.get("/export/pdf")
async def export_pdf():
    policies = await db_service.find("policies")
    
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, 750, "AI Policy Guardian - Executive Summary")
    
    p.setFont("Helvetica", 12)
    y = 700
    
    if not policies:
        p.drawString(50, y, "No policies uploaded yet.")
    
    for policy in policies:
        meta = policy.get("metadata", {})
        title = meta.get("title", "Untitled")
        version = meta.get("version", "1.0")
        p.drawString(50, y, f"Policy: {title} (v{version})")
        y -= 25
        if y < 50:
            p.showPage()
            p.setFont("Helvetica", 12)
            y = 750
            
    p.save()
    buffer.seek(0)
    
    return StreamingResponse(buffer, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=executive_summary.pdf"})
