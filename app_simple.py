"""
Servidor Backend para Certificados Automatizados de Skalers
Versión simplificada para Render
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel
from datetime import datetime
import os
import json
import uuid
from pathlib import Path

# Importar el generador de certificados
try:
    from certificate_generator_final import FinalCertificateGenerator
except:
    from certificate_generator import CertificateGenerator as FinalCertificateGenerator

# Crear app FastAPI
app = FastAPI(
    title="Skalers Certificate System",
    version="1.0.0",
    description="Sistema automatizado de certificados para Skalers"
)

# Variables de configuración
WHOP_API_KEY = os.getenv("WHOP_API_KEY", "")
COURSE_ID = os.getenv("COURSE_ID", "")

# Crear directorio de certificados
Path("certificates").mkdir(exist_ok=True)

# Inicializar generador
try:
    cert_gen = FinalCertificateGenerator(output_dir="certificates")
except:
    cert_gen = None


class CertificateRequest(BaseModel):
    """Modelo para solicitud de certificado"""
    student_name: str
    student_email: str
    completion_date: str = None
    course_duration_days: int = 30


@app.get("/")
async def root():
    """Endpoint raíz para verificar que el servidor está activo"""
    return {
        "status": "active",
        "service": "Skalers Certificate System",
        "version": "1.0.0",
        "url": "https://skalers-certificates.onrender.com"
    }


@app.post("/api/generate-certificate")
async def generate_certificate(data: CertificateRequest):
    """
    Endpoint para generar un certificado
    Recibe datos del estudiante y genera el PDF
    """
    try:
        # Validar datos
        if not data.student_name or not data.student_email:
            raise HTTPException(status_code=400, detail="Nombre y email requeridos")
        
        # Usar fecha actual si no se proporciona
        if not data.completion_date:
            completion_date = datetime.now()
        else:
            try:
                completion_date = datetime.fromisoformat(data.completion_date)
            except:
                completion_date = datetime.now()
        
        # Generar número de certificado único
        cert_number = f"CERT-{completion_date.year}-{str(uuid.uuid4())[:8].upper()}"
        
        # Generar certificado
        if cert_gen:
            cert_path = cert_gen.generate_certificate(
                student_name=data.student_name,
                completion_date=completion_date,
                certificate_number=cert_number,
                course_duration_days=data.course_duration_days
            )
            
            return {
                "status": "success",
                "message": "Certificado generado exitosamente",
                "certificate_id": cert_number,
                "student_name": data.student_name,
                "student_email": data.student_email,
                "completion_date": completion_date.isoformat(),
                "certificate_path": cert_path
            }
        else:
            raise HTTPException(status_code=500, detail="Error al inicializar generador")
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "student_name": data.student_name
        }


@app.post("/webhook/course-completed")
async def webhook_course_completed(request: Request):
    """
    Webhook para recibir eventos de Whop cuando se completa un curso
    """
    try:
        body = await request.json()
        
        # Extraer datos del webhook
        student_name = body.get("user", {}).get("name", "Estudiante")
        student_email = body.get("user", {}).get("email", "")
        completion_date = body.get("completed_at", datetime.now().isoformat())
        
        # Generar certificado
        cert_number = f"CERT-{datetime.now().year}-{str(uuid.uuid4())[:8].upper()}"
        
        if cert_gen:
            cert_path = cert_gen.generate_certificate(
                student_name=student_name,
                completion_date=completion_date,
                certificate_number=cert_number,
                course_duration_days=30
            )
            
            return {
                "status": "success",
                "message": "Certificado generado desde webhook",
                "certificate_id": cert_number,
                "student_name": student_name,
                "student_email": student_email
            }
    
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "message": str(e)}
        )


@app.get("/api/certificate/{cert_id}")
async def get_certificate(cert_id: str):
    """Endpoint para descargar un certificado"""
    try:
        # Buscar certificado en la carpeta
        cert_dir = Path("certificates")
        for cert_file in cert_dir.glob(f"*{cert_id}*.pdf"):
            return FileResponse(
                cert_file,
                media_type="application/pdf",
                filename=cert_file.name
            )
        
        raise HTTPException(status_code=404, detail="Certificado no encontrado")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check para Render"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
