from fastapi import FastAPI
from app.routers import pdfTotxtRouter
import uvicorn

app = FastAPI(title="Procesador de PDF a Texto")

app.include_router(pdfTotxtRouter.router, prefix="/api")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)