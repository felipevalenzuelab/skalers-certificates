# 🔗 Configuración de Webhooks - Guía Paso a Paso

Esta guía te ayudará a configurar la automatización para que Whop envíe eventos cuando alguien termina el curso "Affiliate Mastery".

## 📌 Información Importante

- **Course ID**: `cors_3fRaRW1M9UerNTPqsRxzh`
- **Webhook URL**: `http://tu-servidor.com/webhook/whop`
- **Evento a escuchar**: `course.completed` o `courselessoninteraction.completed`

## 🛠️ Opción 1: Usar Zapier (Recomendado - Sin Código)

Zapier es la forma más fácil de conectar Whop con nuestro servidor.

### Paso 1: Crear cuenta en Zapier

1. Ve a https://zapier.com/
2. Crea una cuenta gratuita
3. Inicia sesión

### Paso 2: Crear nuevo Zap

1. Click en **"Create Zap"**
2. Busca **"Whop"** en el campo de búsqueda
3. Selecciona **"Whop"**

### Paso 3: Configurar Trigger (Disparador)

1. **Choose Trigger Event**: Busca y selecciona **"Course Completed"** o **"Lesson Completed"**
2. Click en **"Continue"**
3. **Conecta tu cuenta de Whop**:
   - Click en **"Sign in with Whop"**
   - Inicia sesión con tu cuenta
   - Autoriza a Zapier

### Paso 4: Probar el Trigger

1. Click en **"Test Trigger"**
2. Espera a que Zapier busque eventos recientes
3. Si hay datos, selecciona uno para probar

### Paso 5: Configurar Action (Acción)

1. Click en **"Continue"**
2. Busca **"Webhooks by Zapier"**
3. Selecciona **"Webhooks by Zapier"**

### Paso 6: Configurar Webhook

1. **Choose Action Event**: Selecciona **"POST"**
2. Click en **"Continue"**
3. Completa los campos:

**URL**: `http://tu-servidor.com/webhook/whop`

**Payload Type**: `JSON`

**Data**:
```json
{
  "event_type": "course.completed",
  "user": {
    "name": "{{name}}",
    "email": "{{email}}"
  },
  "completion_date": "{{created_at}}",
  "course_id": "cors_3fRaRW1M9UerNTPqsRxzh"
}
```

### Paso 7: Probar y Activar

1. Click en **"Test Action"**
2. Deberías ver una respuesta exitosa
3. Click en **"Publish Zap"**
4. ¡Listo! El Zap está activo

---

## 🛠️ Opción 2: Usar Make.com (Alternativa a Zapier)

Make.com es similar a Zapier pero con más opciones de personalización.

### Paso 1: Crear cuenta en Make

1. Ve a https://make.com/
2. Crea una cuenta gratuita
3. Inicia sesión

### Paso 2: Crear nuevo escenario

1. Click en **"Create a new scenario"**
2. Busca **"Whop"**
3. Selecciona **"Whop"**

### Paso 3: Configurar Trigger

1. **Choose a trigger module**: Selecciona **"Watch Course Completions"** o **"Watch Lesson Completions"**
2. Click en **"Add"**
3. **Conecta tu cuenta de Whop**:
   - Click en **"Add"** (junto a Connection)
   - Inicia sesión con tu cuenta de Whop
   - Autoriza a Make

### Paso 4: Configurar HTTP Request

1. Click en **"+"** para agregar un módulo
2. Busca **"HTTP"**
3. Selecciona **"Make a request"**

### Paso 5: Configurar detalles del HTTP

1. **URL**: `http://tu-servidor.com/webhook/whop`
2. **Method**: `POST`
3. **Content-type**: `application/json`
4. **Request body**:
   ```json
   {
     "event_type": "course.completed",
     "user": {
       "name": "{{1.user.name}}",
       "email": "{{1.user.email}}"
     },
     "completion_date": "{{1.completed_at}}",
     "course_id": "cors_3fRaRW1M9UerNTPqsRxzh"
   }
   ```

### Paso 6: Guardar y Activar

1. Click en **"Save"**
2. Click en el botón de encendido para activar
3. ¡Listo!

---

## 🛠️ Opción 3: Configurar directamente en Whop (Avanzado)

Si Whop tiene webhooks nativos, puedes configurarlos directamente.

### Paso 1: Acceder a Webhooks en Whop

1. Ve a https://whop.com/dashboard/
2. Click en **Settings** o **Configuración**
3. Busca **"Webhooks"** o **"Developer"**
4. Click en **"Webhooks"**

### Paso 2: Crear nuevo Webhook

1. Click en **"Create Webhook"** o **"New Webhook"**
2. Completa los campos:

| Campo | Valor |
|-------|-------|
| **URL** | `http://tu-servidor.com/webhook/whop` |
| **Event** | `course.completed` |
| **Active** | ✅ Sí |

3. Click en **"Create"** o **"Save"**

### Paso 3: Obtener Secret (Opcional)

1. Si Whop genera un "Secret" o "Signing Secret", cópialo
2. Pégalo en tu `config.env`:
   ```env
   WHOP_WEBHOOK_SECRET=tu_secret_aqui
   ```

### Paso 4: Probar Webhook

1. Whop debería tener un botón **"Test"** o **"Send Test"**
2. Click para enviar un evento de prueba
3. Verifica que tu servidor reciba la solicitud

---

## 🔍 Verificar que funciona

### 1. Revisar logs del servidor

Si ejecutas el servidor localmente:

```bash
python3 app.py
```

Deberías ver logs como:

```
✅ Certificado generado para Juan Pérez: 550e8400-e29b-41d4-a716-446655440000
```

### 2. Verificar en Zapier/Make

1. Ve a tu Zap/Escenario
2. Busca la sección **"Activity"** o **"Logs"**
3. Deberías ver eventos procesados

### 3. Verificar certificados generados

```bash
ls -la certificates/
```

Deberías ver archivos PDF con nombres como:
```
Certificado_juan_perez_20240311.pdf
```

---

## 🚨 Solución de Problemas

### El webhook no se dispara

**Problema**: No recibo eventos cuando alguien termina el curso

**Soluciones**:
1. Verifica que el Course ID sea correcto: `cors_3fRaRW1M9UerNTPqsRxzh`
2. Verifica que la URL del webhook sea accesible desde internet
3. Comprueba que el evento sea `course.completed` (no otro)
4. Revisa los logs de Zapier/Make para errores

### Error 400 o 401

**Problema**: El webhook envía error 400 o 401

**Soluciones**:
1. Verifica que el JSON sea válido
2. Comprueba que los campos de nombre y email existan
3. Verifica que el servidor esté corriendo

### El servidor no recibe nada

**Problema**: El servidor no recibe solicitudes del webhook

**Soluciones**:
1. Verifica que la URL sea accesible: `curl http://tu-servidor.com/webhook/whop`
2. Comprueba que el firewall no bloquee la puerta 8000
3. Verifica que uses HTTPS en producción (si es requerido)

### Los certificados no se generan

**Problema**: El webhook se recibe pero no hay certificados

**Soluciones**:
1. Verifica que `certificate_generator.py` funcione:
   ```bash
   python3 certificate_generator.py
   ```
2. Comprueba que `logo.png` y `firma.jpg` existan
3. Revisa los permisos de la carpeta `certificates/`

---

## 📞 Prueba Manual

Si quieres probar sin esperar a que alguien termine el curso:

```bash
curl -X POST http://localhost:8000/webhook/whop \
  -H "Content-Type: application/json" \
  -d '{
    "event_type": "course.completed",
    "user": {
      "name": "Juan Pérez García",
      "email": "juan@example.com"
    },
    "completion_date": "2024-03-11",
    "course_id": "cors_3fRaRW1M9UerNTPqsRxzh"
  }'
```

Deberías recibir:

```json
{
  "status": "processing",
  "message": "Certificado en generación",
  "student": "Juan Pérez García"
}
```

---

## ✅ Checklist de Configuración

- [ ] Creé una cuenta en Zapier o Make
- [ ] Conecté mi cuenta de Whop
- [ ] Configuré el trigger para "Course Completed"
- [ ] Agregué el webhook HTTP POST
- [ ] La URL del webhook es correcta
- [ ] El servidor está corriendo
- [ ] Probé el webhook manualmente
- [ ] Recibí un certificado de prueba
- [ ] El certificado se ve bien

---

## 📚 Recursos Útiles

- [Documentación de Zapier](https://zapier.com/help)
- [Documentación de Make](https://www.make.com/en/help)
- [Documentación de Whop API](https://docs.whop.com/)

---

**¿Necesitas ayuda?** Contacta al equipo de Skalers.

**Versión**: 1.0.0  
**Última actualización**: Marzo 2026
