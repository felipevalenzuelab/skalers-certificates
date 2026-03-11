# 🎓 Guía de Instalación - Skalers Certificate System

Sistema automatizado de certificados para el curso "Affiliate Mastery" en Whop.

## 📋 Requisitos Previos

- Python 3.8+
- pip (gestor de paquetes de Python)
- Cuenta en Whop con acceso a API
- Acceso al dashboard de Whop

## 🚀 Instalación Rápida

### 1. Clonar o descargar el proyecto

```bash
cd /home/ubuntu/skalers-certificates
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Verificar que los archivos estén en su lugar

```bash
ls -la
```

Deberías ver:
- `logo.png` - Logo de Skalers
- `firma.jpg` - Firma de Francisco Javier Valenzuela Barriga
- `app.py` - Servidor backend
- `certificate_generator.py` - Generador de certificados
- `config.env` - Configuración

## ⚙️ Configuración

### Paso 1: Verificar config.env

Abre `config.env` y verifica que tenga:

```env
WHOP_API_KEY=apik_r3Bje9bhSdbop_C2541516_Dk2izj5vXRvKz3gGwUXmE3nj_Tn4lsGuz4y1tNzsW8g
COURSE_ID=cors_3fRaRW1M9UerNTPqsRxzh
```

### Paso 2: Obtener Webhook Secret (Opcional pero recomendado)

1. Ve a https://whop.com/dashboard/
2. Abre **Settings** → **Webhooks** o **Developer**
3. Busca o crea un webhook para eventos de cursos
4. Copia el "Secret" o "Signing Secret"
5. Pégalo en `config.env` como `WHOP_WEBHOOK_SECRET=tu_secret_aqui`

## 🧪 Pruebas

### Generar certificado de prueba

```bash
python3 certificate_generator.py
```

Debería crear un archivo en `certificates/` con un certificado de ejemplo.

### Iniciar el servidor

```bash
python3 app.py
```

Deberías ver:

```
╔════════════════════════════════════════════════════════════╗
║     Skalers Certificate System - Backend Server           ║
║                                                            ║
║  Servidor iniciado en: http://localhost:8000              ║
║  Documentación: http://localhost:8000/docs                ║
║  Webhook: http://localhost:8000/webhook/whop              ║
╚════════════════════════════════════════════════════════════╝
```

### Probar endpoints

En otra terminal:

```bash
# Ver estado del servidor
curl http://localhost:8000/

# Ver configuración
curl http://localhost:8000/api/config

# Generar certificado manualmente
curl -X POST http://localhost:8000/api/generate-certificate \
  -H "Content-Type: application/json" \
  -d '{
    "student_name": "Juan Pérez García",
    "student_email": "juan@example.com",
    "completion_date": "2024-03-11",
    "course_duration_days": 30
  }'
```

## 🔗 Configurar Webhook en Whop

### Opción 1: Usar Zapier (Recomendado - Sin código)

1. Ve a https://zapier.com/
2. Crea un nuevo Zap
3. **Trigger**: Whop → "Course Completed"
4. **Action**: Webhook → "POST"
5. URL del webhook: `http://tu-servidor.com/webhook/whop`
6. Mapea los datos del estudiante

### Opción 2: Configurar webhook directamente en Whop

1. Ve a https://whop.com/dashboard/
2. Settings → Webhooks
3. Nuevo webhook:
   - **URL**: `http://tu-servidor.com/webhook/whop`
   - **Evento**: `course.completed` o `courselessoninteraction.completed`
   - **Secret**: (copia el secret a config.env)

### Opción 3: Usar Make.com (Alternativa a Zapier)

1. Ve a https://make.com/
2. Crea un nuevo escenario
3. **Trigger**: Whop → "Watch Course Completions"
4. **Action**: HTTP → "Make a request"
5. Configura como se describe arriba

## 📦 Desplegar en Producción

### Opción A: En tu servidor (VPS, Heroku, etc.)

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar con Gunicorn (producción)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Opción B: Con Docker

```bash
# Crear Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
EOF

# Construir imagen
docker build -t skalers-certs .

# Ejecutar
docker run -p 8000:8000 skalers-certs
```

### Opción C: Heroku

```bash
# Crear Procfile
echo "web: uvicorn app:app --host 0.0.0.0 --port $PORT" > Procfile

# Deploy
git push heroku main
```

## 🔐 Seguridad

- **Nunca** compartas tu API Key públicamente
- Usa variables de entorno en producción
- Habilita el webhook secret para verificar solicitudes
- Usa HTTPS en producción

## 📊 Monitoreo

El servidor proporciona endpoints para monitoreo:

```bash
# Health check
curl http://localhost:8000/health

# Ver configuración
curl http://localhost:8000/api/config

# Ver estado de un certificado
curl http://localhost:8000/api/status/{certificate_id}
```

## 🐛 Solución de Problemas

### Error: "No module named 'fastapi'"

```bash
pip install -r requirements.txt
```

### Error: "No se puede cargar logo.png"

Verifica que `logo.png` y `firma.jpg` estén en el directorio raíz del proyecto.

### El webhook no se dispara

1. Verifica que la URL del webhook sea accesible desde internet
2. Comprueba que el Course ID sea correcto
3. Revisa los logs del servidor
4. Verifica que el evento sea `course.completed` o `courselessoninteraction.completed`

### Los certificados no se generan

1. Verifica que `certificate_generator.py` funcione:
   ```bash
   python3 certificate_generator.py
   ```
2. Comprueba los permisos de escritura en el directorio `certificates/`
3. Revisa los logs del servidor

## 📞 Soporte

Para problemas o preguntas, contacta al equipo de Skalers.

## 📝 Estructura del Proyecto

```
skalers-certificates/
├── app.py                      # Servidor FastAPI
├── certificate_generator.py    # Generador de certificados
├── config.env                  # Configuración
├── requirements.txt            # Dependencias
├── logo.png                    # Logo de Skalers
├── firma.jpg                   # Firma de Pancho
├── certificates/               # Carpeta de certificados generados
├── SETUP.md                    # Esta guía
└── README.md                   # Documentación general
```

## 🎯 Flujo de Funcionamiento

1. **Estudiante termina el curso** en Whop
2. **Whop envía webhook** al servidor
3. **Servidor extrae datos** del estudiante
4. **Generador crea PDF** con certificado personalizado
5. **Se almacena en BD** con ID único
6. **Estudiante descarga** desde Whop o por email

---

**Versión**: 1.0.0  
**Última actualización**: Marzo 2026  
**Mantenedor**: Skalers Team
