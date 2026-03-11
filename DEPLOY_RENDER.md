# 🚀 Desplegar en Render (Gratis)

Guía paso a paso para desplegar el servidor de certificados en Render.

## ✅ Requisitos

- Cuenta en GitHub (gratis)
- Cuenta en Render (gratis)
- Los archivos del proyecto

## 📋 Paso 1: Crear repositorio en GitHub

### 1.1 Crear cuenta en GitHub (si no tienes)
1. Ve a https://github.com/signup
2. Crea una cuenta gratis
3. Verifica tu email

### 1.2 Crear nuevo repositorio
1. Ve a https://github.com/new
2. Nombre del repositorio: `skalers-certificates`
3. Descripción: `Sistema automatizado de certificados para Skalers`
4. Privado o Público (tu elección)
5. Click en **"Create repository"**

### 1.3 Subir los archivos
En tu computadora, abre una terminal y ejecuta:

```bash
cd /ruta/a/skalers-certificates

# Inicializar git
git init

# Agregar todos los archivos
git add .

# Hacer commit
git commit -m "Initial commit: Sistema de certificados"

# Agregar repositorio remoto (reemplaza TU_USUARIO)
git remote add origin https://github.com/TU_USUARIO/skalers-certificates.git

# Subir a GitHub
git branch -M main
git push -u origin main
```

## 🎯 Paso 2: Desplegar en Render

### 2.1 Conectar Render con GitHub
1. Ve a https://render.com
2. Click en **"Sign up"** (o inicia sesión)
3. Elige **"GitHub"** como método de registro
4. Autoriza a Render

### 2.2 Crear nuevo servicio
1. En el dashboard de Render, click en **"New +"**
2. Selecciona **"Web Service"**
3. Click en **"Connect a repository"**

### 2.3 Seleccionar repositorio
1. Busca `skalers-certificates`
2. Click en **"Connect"**

### 2.4 Configurar el servicio
Completa los campos:

| Campo | Valor |
|-------|-------|
| **Name** | `skalers-certificates` |
| **Environment** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn app:app --host 0.0.0.0 --port $PORT` |
| **Plan** | `Free` |

### 2.5 Variables de entorno
1. Scroll down a **"Environment"**
2. Agrega estas variables:

```
WHOP_API_KEY=apik_r3Bje9bhSdbop_C2541516_Dk2izj5vXRvKz3gGwUXmE3nj_Tn4lsGuz4y1tNzsW8g
COURSE_ID=cors_3fRaRW1M9UerNTPqsRxzh
```

### 2.6 Desplegar
1. Click en **"Create Web Service"**
2. Espera a que termine el despliegue (5-10 minutos)
3. Verás una URL como: `https://skalers-certificates.onrender.com`

## ✅ Verificar que funciona

Una vez desplegado, abre en el navegador:

```
https://skalers-certificates.onrender.com/
```

Deberías ver:
```json
{
  "status": "active",
  "service": "Skalers Certificate System",
  "version": "1.0.0"
}
```

## 🔗 Tu URL del servidor

**Copia esta URL, la necesitarás para Make.com:**

```
https://skalers-certificates.onrender.com
```

## 🐛 Solución de problemas

### El servicio no se despliega
1. Verifica que `requirements.txt` esté en el repositorio
2. Verifica que `Procfile` esté en el repositorio
3. Revisa los logs en Render

### Error: "Module not found"
1. Asegúrate que `requirements.txt` tiene todas las dependencias
2. Vuelve a hacer push a GitHub
3. Render redesplegará automáticamente

### El servidor se detiene después de 15 minutos
- En el plan Free de Render, los servicios se duermen si no hay actividad
- Esto es normal, se despiertan cuando reciben una solicitud

## 📝 Próximo paso

Una vez que tengas la URL del servidor, sigue la guía **MAKE_SETUP.md** para conectar con Make.com.

---

**¡Listo!** Tu servidor está en la nube y funcionando 24/7.
