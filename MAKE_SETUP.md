# 🔗 Configurar Make.com para Certificados Automáticos

Guía paso a paso para conectar Make.com con Whop y el servidor de certificados.

## 📋 Requisitos

- ✅ Cuenta en Make.com (ya tienes)
- ✅ Servidor desplegado en Render (URL del servidor)
- ✅ Cuenta en Whop con API Key

## 🎯 Paso 1: Crear nuevo escenario en Make

### 1.1 Acceder a Make
1. Ve a https://make.com
2. Inicia sesión con tu cuenta
3. Click en **"Create a new scenario"** o **"New"**

### 1.2 Nombrar el escenario
- Nombre: `Skalers - Certificados Automáticos`
- Click en **"Create"**

## 🔄 Paso 2: Agregar Trigger (Disparador)

### 2.1 Buscar módulo de Whop
1. En el canvas, click en el símbolo **"+"**
2. Busca **"Whop"**
3. Si no aparece, busca **"HTTP"** y usa webhook manual

### 2.2 Configurar Whop (si aparece)
1. Selecciona **"Watch Course Completions"** o similar
2. Click en **"Add"**
3. **Conecta tu cuenta de Whop**:
   - Click en el campo de conexión
   - Inicia sesión con Whop
   - Autoriza a Make

### 2.3 Si no aparece Whop
Usa **HTTP Webhook** como alternativa:
1. Busca **"HTTP"**
2. Selecciona **"Make a request"** o **"Webhooks"**
3. Copia la URL del webhook que te genera

## 📤 Paso 3: Agregar acción (Generar certificado)

### 3.1 Agregar módulo HTTP
1. Click en **"+"** para agregar siguiente módulo
2. Busca **"HTTP"**
3. Selecciona **"Make a request"**
4. Click en **"Add"**

### 3.2 Configurar HTTP Request
Completa los campos:

| Campo | Valor |
|-------|-------|
| **URL** | `https://skalers-certificates.onrender.com/api/generate-certificate` |
| **Method** | `POST` |
| **Headers** | `Content-Type: application/json` |

### 3.3 Configurar Body (Datos)
En el campo **"Request body"**, selecciona **"JSON"** y pega:

```json
{
  "student_name": "{{1.user.name}}",
  "student_email": "{{1.user.email}}",
  "completion_date": "{{now}}",
  "course_duration_days": 30
}
```

**Nota:** Reemplaza `{{1.user.name}}` con el campo correcto de Whop según el evento.

## 🧪 Paso 4: Probar el escenario

### 4.1 Ejecutar prueba
1. Click en **"Run once"** o **"Test"**
2. Verifica que no haya errores
3. Deberías recibir una respuesta con el `certificate_id`

### 4.2 Si hay error
- Verifica la URL del servidor
- Verifica que el servidor esté corriendo
- Revisa los logs en Render

## ✅ Paso 5: Activar el escenario

### 5.1 Encender el escenario
1. En la esquina superior izquierda, verás un botón de encendido/apagado
2. Click para **activar** el escenario
3. El escenario está activo cuando está **verde**

### 5.2 Verificar estado
- El escenario ahora está escuchando a Whop
- Cuando alguien termina el curso, se genera automáticamente el certificado

## 📊 Monitoreo

### Ver ejecuciones
1. En el panel de Make, ve a **"Executions"** o **"History"**
2. Verás cada vez que se ejecutó el escenario
3. Puedes ver detalles de cada ejecución

## 🔍 Verificar que funciona

### Prueba manual en Whop
1. Ve a tu dashboard de Whop
2. Marca un curso como completado (o usa un usuario de prueba)
3. Espera 30 segundos
4. Verifica en Make que se ejecutó el escenario
5. Verifica que el certificado se generó

## 🐛 Solución de problemas

### El escenario no se ejecuta
- Verifica que esté **activado** (verde)
- Verifica que Whop esté enviando eventos
- Revisa los logs en Make

### Error 404 en HTTP
- Verifica que la URL del servidor sea correcta
- Verifica que el servidor esté corriendo en Render
- Prueba la URL en el navegador

### Error 500 en HTTP
- Revisa los logs del servidor en Render
- Verifica que los datos enviados sean correctos
- Verifica que el certificado_generator.py funcione

### No recibo certificados
- Verifica que el evento sea "course.completed"
- Verifica que el nombre del estudiante se envíe correctamente
- Revisa los logs en Make

## 📝 Próximos pasos

1. **Monitorear**: Revisa Make regularmente para ver que todo funcione
2. **Optimizar**: Ajusta los datos que se envían según necesites
3. **Escalar**: Agrega más cursos si lo necesitas

## 📞 Resumen

| Componente | Estado |
|-----------|--------|
| Servidor en Render | ✅ Corriendo |
| Make.com configurado | ✅ Activo |
| Whop conectado | ✅ Enviando eventos |
| Certificados automáticos | ✅ Generándose |

---

**¡Listo!** Ahora los certificados se generan automáticamente cuando alguien termina el curso.
