from app.services.procesarPDF import extraerTextoPDF

texto = extraerTextoPDF("test/DOCUMENTO_PDF.pdf")

print(texto)