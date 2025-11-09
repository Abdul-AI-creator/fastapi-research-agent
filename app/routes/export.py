from fastapi import APIRouter, HTTPException
from ..models.schemas import ExportPdfIn
from ..utils import pdf_generator

router = APIRouter()

@router.post("/pdf")
async def export_pdf(data: ExportPdfIn):
    try:
        path = pdf_generator.create_pdf_from_markdown(data.markdown)
        return {"pdf_path": path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
