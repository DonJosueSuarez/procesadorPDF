from fastapi import APIRouter, File, UploadFile
from app.services.procesarPDF import extraerTextosPDF
import shutil
import tempfile

router = APIRouter()

@router.post("/pdf-to-txt")
async def procesar_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        return {"error": "Solo se aceptan archivos PDF"}

    # Guardar el PDF temporalmente
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        shutil.copyfileobj(file.file, tmp)
        ruta_temporal = tmp.name

    # Procesar el PDF
    rutas_txt = extraerTextosPDF([ruta_temporal])

    return {"archivos_txt": rutas_txt}