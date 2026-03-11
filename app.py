"""
Servidor Backend para Certificados Automatizados de Skalers
Recibe webhooks de Whop cuando un estudiante termina el curso
y genera automáticamente su certificado PDF
"""

from fastapi import FastAPI, Request, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from datetime import datetime
import os
import json
import uuid
import hmac
import hashlib
from pathlib import Path
from certificate_generator import CertificateGenerator

# Configuración
app = FastAPI(title="Skalers Certificate System", version="1.0.0")

# Variables de configuración (se actualizan después)
WHOP_API_KEY = os.getenv("WHOP_API_KEY", "")
WHOP_WEBHOOK_SECRET = os.getenv("WHOP_WEBHOOK_SECRET", "")
COURSE_ID = os.getenv("COURSE_ID", "")

# Base de datos en memoria (en producción usar una BD real)
certificates_db = {}

# Inicializar generador de certificados
cert_generator = CertificateGenerator(output_dir="certificates")

# Crear directorio de certificados si no existe
Path("certificates").mkdir(exist_ok=True)


class StudentCertificateData(BaseModel):
    """Modelo para datos de estudiante"""
    student_name: str
    student_email: str
    completion_date: str
    course_duration_days: int = 30


class CertificateRequest(BaseModel):
    """Modelo para solicitud manual de certificado"""
    student_name: str
    student_email: str
    completion_date: str
    course_duration_days: int = 30


@app.get("/")
async def root():
    """Endpoint raíz - verificar que el servidor está activo"""
    return {
        "status": "active",
        "service": "Skalers Certificate System",
        "version": "1.0.0",
        "endpoints": {
            "webhook": "/webhook/whop",
            "generate": "/api/generate-certificate",
            "download": "/api/download/{certificate_id}",
            "status": "/api/status",
            "config": "/api/config"
        }
    }


@app.get("/health")
async def health_check():
    """Health check para monitoreo"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}


@app.post("/webhook/whop")
async def whop_webhook(request: Request, background_tasks: BackgroundTasks):
    """
    Recibe webhooks de Whop cuando un estudiante completa el curso
    
    Eventos esperados:
    - course.lesson_completed
    - course.completed
    """
    
    try:
        # Obtener el body
        body = await request.body()
        
        # Verificar firma del webhook (opcional pero recomendado)
        signature = request.headers.get("x-whop-signature", "")
        if WHOP_WEBHOOK_SECRET and not verify_webhook_signature(body, signature):
            raise HTTPException(status_code=401, detail="Invalid webhook signature")
        
        # Parsear JSON
        data = json.loads(body)
        
        # Verificar que es un evento de completación de curso
        event_type = data.get("event_type", "")
        
        if event_type == "course.completed" or event_type == "courselessoninteraction.completed":
            # Extraer datos del estudiante
            student_data = extract_student_data(data)
            
            if student_data:
                # Generar certificado en background
                background_tasks.add_task(
                    generate_and_store_certificate,
                    student_data
                )
                
                return {
                    "status": "processing",
                    "message": "Certificado en generación",
                    "student": student_data.get("student_name")
                }
        
        return {"status": "received", "event_type": event_type}
    
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON")
    except Exception as e:
        print(f"Error en webhook: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/generate-certificate")
async def generate_certificate_manual(cert_request: CertificateRequest, background_tasks: BackgroundTasks):
    """
    Endpoint para generar certificados manualmente (para pruebas)
    """
    
    student_data = {
        "student_name": cert_request.student_name,
        "student_email": cert_request.student_email,
        "completion_date": cert_request.completion_date,
        "course_duration_days": cert_request.course_duration_days
    }
    
    # Generar certificado
    certificate_id = await generate_and_store_certificate(student_data)
    
    return {
        "status": "success",
        "certificate_id": certificate_id,
        "student_name": student_data["student_name"],
        "download_url": f"/api/download/{certificate_id}"
    }


@app.get("/api/download/{certificate_id}")
async def download_certificate(certificate_id: str):
    """
    Descargar certificado PDF
    """
    
    if certificate_id not in certificates_db:
        raise HTTPException(status_code=404, detail="Certificado no encontrado")
    
    cert_info = certificates_db[certificate_id]
    file_path = cert_info["file_path"]
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Archivo de certificado no encontrado")
    
    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename=f"Certificado_{cert_info['student_name'].replace(' ', '_')}.pdf"
    )


@app.get("/api/status/{certificate_id}")
async def certificate_status(certificate_id: str):
    """
    Obtener estado de un certificado
    """
    
    if certificate_id not in certificates_db:
        raise HTTPException(status_code=404, detail="Certificado no encontrado")
    
    cert_info = certificates_db[certificate_id]
    
    return {
        "certificate_id": certificate_id,
        "student_name": cert_info["student_name"],
        "student_email": cert_info["student_email"],
        "completion_date": cert_info["completion_date"],
        "created_at": cert_info["created_at"],
        "status": "ready",
        "download_url": f"/api/download/{certificate_id}"
    }


@app.get("/api/config")
async def get_config():
    """
    Obtener configuración actual (sin datos sensibles)
    """
    return {
        "webhook_url": "/webhook/whop",
        "course_id": COURSE_ID if COURSE_ID else "NO CONFIGURADO",
        "webhook_secret_configured": bool(WHOP_WEBHOOK_SECRET),
        "certificates_generated": len(certificates_db),
        "certificate_storage": "certificates/"
    }


@app.post("/api/config/update")
async def update_config(config_data: dict):
    """
    Actualizar configuración (para desarrollo)
    """
    global COURSE_ID, WHOP_API_KEY, WHOP_WEBHOOK_SECRET
    
    if "course_id" in config_data:
        COURSE_ID = config_data["course_id"]
    if "whop_api_key" in config_data:
        WHOP_API_KEY = config_data["whop_api_key"]
    if "whop_webhook_secret" in config_data:
        WHOP_WEBHOOK_SECRET = config_data["whop_webhook_secret"]
    
    return {"status": "updated", "config": get_config()}


# Funciones auxiliares

def verify_webhook_signature(body: bytes, signature: str) -> bool:
    """
    Verifica la firma del webhook de Whop
    """
    if not WHOP_WEBHOOK_SECRET:
        return True  # Si no hay secret configurado, permitir
    
    expected_signature = hmac.new(
        WHOP_WEBHOOK_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()
    
    return hmac.compare_digest(signature, expected_signature)


def extract_student_data(webhook_data: dict) -> dict:
    """
    Extrae datos del estudiante del webhook de Whop
    """
    try:
        # Estructura esperada del webhook de Whop
        # Esto puede variar según el tipo de evento
        
        # Intentar obtener datos de diferentes ubicaciones posibles
        student_name = (
            webhook_data.get("user", {}).get("name") or
            webhook_data.get("student_name") or
            webhook_data.get("data", {}).get("user", {}).get("name") or
            "Estudiante"
        )
        
        student_email = (
            webhook_data.get("user", {}).get("email") or
            webhook_data.get("student_email") or
            webhook_data.get("data", {}).get("user", {}).get("email") or
            ""
        )
        
        completion_date = (
            webhook_data.get("completed_at") or
            webhook_data.get("completion_date") or
            webhook_data.get("data", {}).get("completed_at") or
            datetime.now().isoformat()
        )
        
        # Convertir a formato YYYY-MM-DD si es necesario
        if isinstance(completion_date, str) and "T" in completion_date:
            completion_date = completion_date.split("T")[0]
        
        return {
            "student_name": student_name,
            "student_email": student_email,
            "completion_date": completion_date,
            "course_duration_days": 30  # Por defecto
        }
    
    except Exception as e:
        print(f"Error extrayendo datos del estudiante: {str(e)}")
        return None


async def generate_and_store_certificate(student_data: dict) -> str:
    """
    Genera un certificado y lo almacena en la BD
    """
    try:
        # Generar número único de certificado
        certificate_number = f"CERT-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
        
        # Generar certificado PDF
        file_path = cert_generator.generate_certificate(
            student_name=student_data["student_name"],
            completion_date=student_data["completion_date"],
            certificate_number=certificate_number,
            course_duration_days=student_data.get("course_duration_days", 30)
        )
        
        # Guardar en BD
        certificate_id = str(uuid.uuid4())
        certificates_db[certificate_id] = {
            "student_name": student_data["student_name"],
            "student_email": student_data["student_email"],
            "completion_date": student_data["completion_date"],
            "certificate_number": certificate_number,
            "file_path": file_path,
            "created_at": datetime.now().isoformat(),
            "certificate_id": certificate_id
        }
        
        print(f"✅ Certificado generado para {student_data['student_name']}: {certificate_id}")
        
        return certificate_id
    
    except Exception as e:
        print(f"❌ Error generando certificado: {str(e)}")
        raise


if __name__ == "__main__":
    import uvicorn
    
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║     Skalers Certificate System - Backend Server           ║
    ║                                                            ║
    ║  Servidor iniciado en: http://localhost:8000              ║
    ║  Documentación: http://localhost:8000/docs                ║
    ║  Webhook: http://localhost:8000/webhook/whop              ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
