# ⚡ Guía Rápida - Skalers Certificate System

Comienza en 5 minutos.

## 📦 Lo que tienes

✅ Sistema completo de certificados automatizado  
✅ Generador de PDF profesional  
✅ Servidor backend listo para usar  
✅ Documentación completa  
✅ Ejemplo de certificado funcionando  

## 🎯 Próximos Pasos

### Paso 1: Instalar dependencias (2 min)

```bash
cd /home/ubuntu/skalers-certificates
pip install -r requirements.txt
```

### Paso 2: Probar el generador (1 min)

```bash
python3 certificate_generator.py
```

Verifica que se cree un archivo PDF en `certificates/`

### Paso 3: Iniciar el servidor (1 min)

```bash
python3 app.py
```

Deberías ver:
```
Servidor iniciado en: http://localhost:8000
```

### Paso 4: Configurar webhook en Whop (1 min)

Elige una opción:

**Opción A: Zapier (Más fácil)**
- Ve a https://zapier.com/
- Sigue la guía en [WEBHOOK_SETUP.md](WEBHOOK_SETUP.md) - Opción 1

**Opción B: Make.com (Alternativa)**
- Ve a https://make.com/
- Sigue la guía en [WEBHOOK_SETUP.md](WEBHOOK_SETUP.md) - Opción 2

## ✅ ¿Cómo sé que funciona?

### Prueba manual

En otra terminal:

```bash
curl -X POST http://localhost:8000/api/generate-certificate \
  -H "Content-Type: application/json" \
  -d '{
    "student_name": "Tu Nombre",
    "student_email": "tu@email.com",
    "completion_date": "2024-03-11",
    "course_duration_days": 30
  }'
```

Deberías recibir:
```json
{
  "status": "success",
  "certificate_id": "...",
  "download_url": "/api/download/..."
}
```

### Ver certificados generados

```bash
ls -la certificates/
```

## 🚀 Desplegar en Producción

Una vez que todo funcione localmente, puedes desplegar en:

- **Heroku** (gratis)
- **Render** (gratis)
- **Railway** (gratis)
- **Tu servidor VPS**

Ver [SETUP.md](SETUP.md) para instrucciones detalladas.

## 📚 Documentación Completa

| Archivo | Contenido |
|---------|-----------|
| [README.md](README.md) | Descripción general |
| [SETUP.md](SETUP.md) | Instalación y configuración |
| [WEBHOOK_SETUP.md](WEBHOOK_SETUP.md) | Configurar webhooks en Whop |
| [QUICK_START.md](QUICK_START.md) | Esta guía |

## 🆘 Problemas Comunes

**P: "No module named 'fastapi'"**
```bash
pip install -r requirements.txt
```

**P: "No se puede cargar logo.png"**
Verifica que `logo.png` y `firma.jpg` estén en el directorio actual.

**P: El webhook no funciona**
Sigue la guía [WEBHOOK_SETUP.md](WEBHOOK_SETUP.md) paso a paso.

## 📞 Soporte

¿Necesitas ayuda? Contacta al equipo de Skalers.

---

**¡Listo para empezar!** 🚀

Próximo paso: [WEBHOOK_SETUP.md](WEBHOOK_SETUP.md)
