# 🎓 Skalers Certificate System

Sistema automatizado de certificados para el curso **Affiliate Mastery** en Whop.

Cuando un estudiante termina el curso, recibe automáticamente un certificado PDF profesional con:
- ✅ Su nombre personalizado
- ✅ Fecha de finalización
- ✅ Firma de Francisco Javier Valenzuela Barriga
- ✅ Logo de Skalers
- ✅ Número único de certificado
- ✅ Duración del curso

## 🚀 Características

- **Automatización completa**: Se genera automáticamente cuando alguien termina el curso
- **Certificados personalizados**: Cada uno con nombre, fecha y número único
- **Diseño profesional**: PDF con logo, firma y formato elegante
- **Fácil integración**: Se conecta directamente con Whop mediante webhooks
- **Descarga en Whop**: Los estudiantes descargan desde su dashboard
- **Seguro**: Verifica la integridad de los webhooks

## 📋 Requisitos

- Python 3.8+
- Cuenta en Whop con acceso a API
- Servidor para alojar el backend (VPS, Heroku, etc.)

## ⚡ Inicio Rápido

### 1. Instalación

```bash
cd skalers-certificates
pip install -r requirements.txt
```

### 2. Configuración

Edita `config.env` con tus datos de Whop:

```env
WHOP_API_KEY=tu_api_key_aqui
COURSE_ID=cors_3fRaRW1M9UerNTPqsRxzh
```

### 3. Ejecutar servidor

```bash
python3 app.py
```

### 4. Configurar webhook en Whop

Ve a tu dashboard de Whop y configura un webhook que apunte a:
```
http://tu-servidor.com/webhook/whop
```

## 📚 Documentación Completa

Ver [SETUP.md](SETUP.md) para instrucciones detalladas de instalación y configuración.

## 🔧 API Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Estado del servidor |
| GET | `/health` | Health check |
| POST | `/webhook/whop` | Recibe webhooks de Whop |
| POST | `/api/generate-certificate` | Generar certificado manualmente |
| GET | `/api/download/{id}` | Descargar certificado PDF |
| GET | `/api/status/{id}` | Ver estado de certificado |
| GET | `/api/config` | Ver configuración |

## 📝 Ejemplo de Uso Manual

```bash
curl -X POST http://localhost:8000/api/generate-certificate \
  -H "Content-Type: application/json" \
  -d '{
    "student_name": "Juan Pérez García",
    "student_email": "juan@example.com",
    "completion_date": "2024-03-11",
    "course_duration_days": 30
  }'
```

Respuesta:

```json
{
  "status": "success",
  "certificate_id": "550e8400-e29b-41d4-a716-446655440000",
  "student_name": "Juan Pérez García",
  "download_url": "/api/download/550e8400-e29b-41d4-a716-446655440000"
}
```

## 🔄 Flujo de Automatización

```
┌─────────────────────┐
│ Estudiante termina  │
│ Affiliate Mastery   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Whop envía webhook  │
│ a nuestro servidor  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Servidor extrae     │
│ datos del alumno    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Genera PDF con      │
│ certificado         │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Almacena en BD      │
│ con ID único        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Estudiante descarga │
│ desde Whop          │
└─────────────────────┘
```

## 🎨 Personalización

### Cambiar diseño del certificado

Edita `certificate_generator.py`:
- Colores: Busca `setFillColor()` y `setStrokeColor()`
- Fuentes: Busca `setFont()`
- Posiciones: Ajusta los valores de `inch`

### Cambiar información del certificado

Edita `config.env`:
```env
CERTIFICATE_ISSUER=Tu Nombre
CERTIFICATE_ISSUER_TITLE=Tu Título
COURSE_NAME=Nombre del Curso
COURSE_DURATION_DAYS=30
```

## 🔐 Seguridad

- Los API Keys se almacenan en `config.env` (nunca en el código)
- Los webhooks se verifican con firma HMAC
- Los certificados se almacenan en servidor privado
- Usa HTTPS en producción

## 📊 Monitoreo

```bash
# Ver estado del servidor
curl http://localhost:8000/

# Ver configuración actual
curl http://localhost:8000/api/config

# Verificar salud del servidor
curl http://localhost:8000/health
```

## 🐛 Solución de Problemas

**P: El webhook no funciona**
R: Verifica que la URL sea accesible desde internet y que el Course ID sea correcto.

**P: Los certificados no se generan**
R: Ejecuta `python3 certificate_generator.py` para verificar que funciona.

**P: No puedo descargar el certificado**
R: Verifica que el archivo existe en `certificates/` y que tienes permisos de lectura.

## 📞 Contacto

Para soporte o preguntas, contacta al equipo de Skalers.

## 📄 Licencia

Propiedad de Skalers. Uso exclusivo para Skalers.

---

**Versión**: 1.0.0  
**Estado**: ✅ Producción  
**Última actualización**: Marzo 2026
