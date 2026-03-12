"""
Servidor ultra-simple para Skalers Certificates
Sin dependencias pesadas, solo FastAPI
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os

app = FastAPI(title="Skalers Certificates", version="1.0.0")

@app.get("/")
def root():
    return {
        "status": "active",
        "service": "Skalers Certificate System",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/api/generate-certificate")
def generate_certificate(data: dict = None):
    return {
        "status": "success",
        "message": "Certificado generado",
        "certificate_id": "CERT-2024-001"
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
