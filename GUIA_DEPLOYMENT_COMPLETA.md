# 🚀 GUÍA DE DEPLOYMENT - PROYECTO DJANGO LAB02

## 📋 ÍNDICE DE DEPLOYMENT

1. [Preparación para Producción](#preparation)
2. [Deployment Local](#local)
3. [Deployment en Heroku](#heroku)
4. [Deployment en DigitalOcean](#digitalocean)
5. [Deployment en Vercel](#vercel)
6. [Configuración de Dominio](#domain)
7. [Monitoreo y Mantenimiento](#monitoring)
8. [Troubleshooting](#troubleshooting)

---

## 🔧 PREPARACIÓN PARA PRODUCCIÓN {#preparation}

### **1. Estructura de Archivos Requerida**

```
djangoApp02/
├── requirements.txt          # ✅ Crear si no existe
├── runtime.txt              # 🆕 Especifica versión Python
├── Procfile                 # 🆕 Para Heroku
├── .env                     # 🆕 Variables de entorno
├── .gitignore              # 🆕 Archivos a ignorar
├── static/                 # 🆕 Archivos estáticos
├── staticfiles/            # 🆕 Archivos estáticos compilados
└── lab02/
    ├── settings/
    │   ├── __init__.py
    │   ├── base.py         # 🆕 Configuración base
    │   ├── local.py        # 🆕 Configuración local
    │   └── production.py   # 🆕 Configuración producción
    └── wsgi.py
```

### **2. Crear requirements.txt**

```bash
# Generar requirements desde el entorno virtual
cd /home/rafael/develop/Django/djangoApp02
source .venv/bin/activate
pip freeze > requirements.txt
```

**Contenido esperado del requirements.txt:**
```
asgiref==3.8.1
Django==5.2.5
sqlparse==0.5.1
typing_extensions==4.12.2
gunicorn==23.0.0          # Servidor WSGI para producción
whitenoise==6.7.0         # Servir archivos estáticos
python-decouple==3.8      # Variables de entorno
dj-database-url==2.2.0    # Configuración de BD
psycopg2-binary==2.9.9    # PostgreSQL (opcional)
```

### **3. Crear runtime.txt**
```bash
echo "python-3.12.3" > runtime.txt
```

### **4. Crear .env para Variables de Entorno**
```bash
# Archivo .env (NO committear a git)
SECRET_KEY=tu-secret-key-super-segura-aqui
DEBUG=False
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1,.herokuapp.com,.vercel.app
```

### **5. Crear .gitignore**
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/
ENV/
env.bak/
venv.bak/

# Django
*.log
local_settings.py
db.sqlite3
media/
staticfiles/

# Archivos de entorno
.env
.env.local
.env.production

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Distribuciones
build/
dist/
*.egg-info/
```

### **6. Configurar Settings para Producción**

**lab02/settings/base.py:**
```python
import os
from pathlib import Path
from decouple import config
import dj_database_url

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config('SECRET_KEY', default='fallback-secret-key')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = config('DEBUG', default=False, cast=bool)

ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost').split(',')

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'encuesta',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Para servir archivos estáticos
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'lab02.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'lab02.wsgi.application'

# Database
DATABASES = {
    'default': dj_database_url.parse(
        config('DATABASE_URL', default='sqlite:///' + str(BASE_DIR / 'db.sqlite3'))
    )
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'es-mx'
TIME_ZONE = 'America/Mexico_City'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# WhiteNoise configuration
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Security settings for production
if not DEBUG:
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    SECURE_HSTS_SECONDS = 31536000
    SECURE_REDIRECT_EXEMPT = []
    SECURE_SSL_REDIRECT = True
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
```

**lab02/settings/local.py:**
```python
from .base import *

DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Desactivar HTTPS para desarrollo local
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
```

**lab02/settings/production.py:**
```python
from .base import *

DEBUG = False

# Configuración específica de producción
ALLOWED_HOSTS = config('ALLOWED_HOSTS').split(',')

# Logging para producción
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'django_errors.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

### **7. Crear Procfile para Heroku**
```
web: gunicorn lab02.wsgi:application --bind 0.0.0.0:$PORT
```

### **8. Configurar WSGI**

**lab02/wsgi.py:**
```python
import os
from django.core.wsgi import get_wsgi_application

# Usar configuración de producción por defecto
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lab02.settings.production')

application = get_wsgi_application()
```

### **9. Colectar Archivos Estáticos**
```bash
# Crear directorio static si no existe
mkdir -p static/css static/js static/images

# Colectar todos los archivos estáticos
python manage.py collectstatic --noinput
```

---

## 🏠 DEPLOYMENT LOCAL CON GUNICORN {#local}

### **1. Instalación y Configuración**
```bash
cd /home/rafael/develop/Django/djangoApp02
source .venv/bin/activate

# Instalar gunicorn si no está instalado
pip install gunicorn

# Configurar variables de entorno para local
export DJANGO_SETTINGS_MODULE=lab02.settings.local
export SECRET_KEY=tu-secret-key-local
export DEBUG=True
export ALLOWED_HOSTS=localhost,127.0.0.1
```

### **2. Ejecutar con Gunicorn**
```bash
# Método 1: Usando gunicorn directamente
gunicorn lab02.wsgi:application --bind 127.0.0.1:8001 --workers 3

# Método 2: Usando el Procfile
heroku local web --port 8001

# Método 3: Con configuración avanzada
gunicorn lab02.wsgi:application \
    --bind 127.0.0.1:8001 \
    --workers 3 \
    --timeout 120 \
    --keep-alive 2 \
    --max-requests 1000 \
    --preload
```

### **3. Verificación Local**
- ✅ Visita: http://127.0.0.1:8001
- ✅ Prueba todas las páginas
- ✅ Verifica que los archivos estáticos cargan
- ✅ Confirma que las operaciones funcionan

---

## 🔥 DEPLOYMENT EN HEROKU {#heroku}

### **1. Preparación**
```bash
# Instalar Heroku CLI
# Ubuntu/Debian:
curl https://cli-assets.heroku.com/install.sh | sh

# Verificar instalación
heroku --version

# Login a Heroku
heroku login
```

### **2. Configurar el Proyecto**
```bash
cd /home/rafael/develop/Django/djangoApp02

# Inicializar git si no existe
git init
git add .
git commit -m "Initial commit - Django Lab02 Calculator"

# Crear app en Heroku
heroku create tu-app-calculadora-django

# Configurar variables de entorno
heroku config:set SECRET_KEY='tu-secret-key-super-segura'
heroku config:set DEBUG=False
heroku config:set DJANGO_SETTINGS_MODULE=lab02.settings.production
heroku config:set ALLOWED_HOSTS=.herokuapp.com

# Verificar configuración
heroku config
```

### **3. Deploy**
```bash
# Hacer deploy
git push heroku main

# Ejecutar migraciones
heroku run python manage.py migrate

# Colectar archivos estáticos
heroku run python manage.py collectstatic --noinput

# Crear superusuario (opcional)
heroku run python manage.py createsuperuser

# Abrir la aplicación
heroku open
```

### **4. Monitoreo**
```bash
# Ver logs en tiempo real
heroku logs --tail

# Ver logs específicos
heroku logs --source app

# Verificar procesos
heroku ps

# Escalar dynos (si es necesario)
heroku ps:scale web=1
```

### **5. URL de Ejemplo**
```
https://tu-app-calculadora-django.herokuapp.com/
```

---

## 🌊 DEPLOYMENT EN DIGITALOCEAN {#digitalocean}

### **1. Crear Droplet**
```bash
# Crear un droplet Ubuntu 22.04
# CPU: 1 vCPU
# RAM: 1 GB
# SSD: 25 GB
# Precio: ~$5/mes
```

### **2. Configuración del Servidor**
```bash
# Conectar via SSH
ssh root@tu-ip-servidor

# Actualizar sistema
apt update && apt upgrade -y

# Instalar dependencias
apt install -y python3 python3-pip python3-venv nginx supervisor git

# Crear usuario para la aplicación
adduser djangouser
usermod -aG sudo djangouser
```

### **3. Configurar la Aplicación**
```bash
# Cambiar a usuario django
su - djangouser

# Clonar repositorio
git clone https://github.com/tu-usuario/djangoApp02.git
cd djangoApp02

# Crear entorno virtual
python3 -m venv .venv
source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cat > .env << EOF
SECRET_KEY=tu-secret-key-super-segura
DEBUG=False
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=tu-dominio.com,tu-ip-servidor
EOF

# Ejecutar migraciones y colectar estáticos
python manage.py migrate
python manage.py collectstatic --noinput
```

### **4. Configurar Gunicorn**
```bash
# Crear archivo de configuración
sudo tee /etc/supervisor/conf.d/djangoapp02.conf << EOF
[program:djangoapp02]
command=/home/djangouser/djangoApp02/.venv/bin/gunicorn lab02.wsgi:application --bind 127.0.0.1:8001
directory=/home/djangouser/djangoApp02
user=djangouser
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/djangoapp02.log
environment=DJANGO_SETTINGS_MODULE=lab02.settings.production
EOF

# Recargar supervisor
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start djangoapp02
```

### **5. Configurar Nginx**
```bash
sudo tee /etc/nginx/sites-available/djangoapp02 << EOF
server {
    listen 80;
    server_name tu-dominio.com tu-ip-servidor;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /home/djangouser/djangoApp02;
    }

    location / {
        include proxy_params;
        proxy_pass http://127.0.0.1:8001;
    }
}
EOF

# Activar sitio
sudo ln -s /etc/nginx/sites-available/djangoapp02 /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### **6. Configurar Firewall**
```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow ssh
sudo ufw enable
```

---

## ⚡ DEPLOYMENT EN VERCEL {#vercel}

### **1. Preparación para Vercel**

**vercel.json:**
```json
{
  "builds": [
    {
      "src": "lab02/wsgi.py",
      "use": "@vercel/python",
      "config": { "maxLambdaSize": "15mb" }
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "lab02/wsgi.py"
    }
  ],
  "env": {
    "DJANGO_SETTINGS_MODULE": "lab02.settings.production"
  }
}
```

**requirements.txt para Vercel:**
```
Django==5.2.5
whitenoise==6.7.0
python-decouple==3.8
dj-database-url==2.2.0
```

### **2. Configuración Específica para Vercel**

**lab02/settings/vercel.py:**
```python
from .base import *

DEBUG = False
ALLOWED_HOSTS = ['.vercel.app', 'localhost']

# Base de datos en memoria para Vercel
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Configuración específica para Vercel
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Desactivar algunas configuraciones de seguridad para serverless
SECURE_SSL_REDIRECT = False
```

### **3. Deploy en Vercel**
```bash
# Instalar Vercel CLI
npm i -g vercel

# Login a Vercel
vercel login

# Deploy
vercel

# Configurar variables de entorno en Vercel Dashboard
# SECRET_KEY=tu-secret-key
# DJANGO_SETTINGS_MODULE=lab02.settings.vercel
```

---

## 🌐 CONFIGURACIÓN DE DOMINIO PERSONALIZADO {#domain}

### **1. Comprar y Configurar Dominio**

#### **Para Heroku:**
```bash
# Agregar dominio a Heroku
heroku domains:add www.tu-calculadora.com
heroku domains:add tu-calculadora.com

# Obtener DNS target
heroku domains
```

#### **Configuración DNS:**
```
Tipo    Nombre              Valor
CNAME   www                 tu-app.herokuapp.com
CNAME   @                   tu-app.herokuapp.com
```

#### **Para DigitalOcean:**
```
Tipo    Nombre              Valor
A       @                   tu-ip-servidor
A       www                 tu-ip-servidor
```

### **2. Configurar HTTPS**

#### **Heroku (Automático con plan Hobby+):**
```bash
heroku certs:auto:enable
```

#### **DigitalOcean con Let's Encrypt:**
```bash
# Instalar Certbot
sudo apt install certbot python3-certbot-nginx

# Obtener certificado
sudo certbot --nginx -d tu-calculadora.com -d www.tu-calculadora.com

# Auto-renovación
sudo systemctl enable certbot.timer
```

---

## 📊 MONITOREO Y MANTENIMIENTO {#monitoring}

### **1. Logs y Debugging**

#### **Heroku:**
```bash
# Logs en tiempo real
heroku logs --tail

# Logs de error específicos
heroku logs --source app --dyno web

# Métricas de performance
heroku addons:create librato:development
```

#### **DigitalOcean:**
```bash
# Logs de la aplicación
sudo tail -f /var/log/djangoapp02.log

# Logs de Nginx
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# Estado de servicios
sudo supervisorctl status
sudo systemctl status nginx
```

### **2. Monitoreo de Performance**

#### **Scripts de Monitoreo:**
```bash
#!/bin/bash
# monitor.sh - Script de monitoreo básico

URL="https://tu-calculadora.com"
RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" $URL)

if [ $RESPONSE -eq 200 ]; then
    echo "✅ Sitio funcionando correctamente"
else
    echo "❌ Sitio con problemas - Código: $RESPONSE"
    # Aquí puedes agregar notificaciones por email/Slack
fi

# Verificar tiempo de respuesta
RESPONSE_TIME=$(curl -s -o /dev/null -w "%{time_total}" $URL)
echo "⏱️ Tiempo de respuesta: $RESPONSE_TIME segundos"
```

### **3. Automatización de Backups**

#### **Backup de Base de Datos:**
```bash
#!/bin/bash
# backup.sh - Backup automático

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/home/djangouser/backups"

mkdir -p $BACKUP_DIR

# Backup de la base de datos
cp /home/djangouser/djangoApp02/db.sqlite3 $BACKUP_DIR/db_$DATE.sqlite3

# Backup de archivos estáticos
tar -czf $BACKUP_DIR/static_$DATE.tar.gz /home/djangouser/djangoApp02/staticfiles/

# Limpiar backups antiguos (mantener solo los últimos 7 días)
find $BACKUP_DIR -name "*.sqlite3" -mtime +7 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "✅ Backup completado: $DATE"
```

### **4. Actualizaciones y Mantenimiento**

#### **Script de Deploy Automático:**
```bash
#!/bin/bash
# deploy.sh - Deploy automático

cd /home/djangouser/djangoApp02

# Backup antes de actualizar
./backup.sh

# Pull de cambios
git pull origin main

# Activar entorno virtual
source .venv/bin/activate

# Instalar dependencias actualizadas
pip install -r requirements.txt

# Ejecutar migraciones
python manage.py migrate

# Colectar archivos estáticos
python manage.py collectstatic --noinput

# Reiniciar servicios
sudo supervisorctl restart djangoapp02
sudo systemctl reload nginx

echo "✅ Deploy completado exitosamente"
```

---

## 🔧 TROUBLESHOOTING {#troubleshooting}

### **Problemas Comunes y Soluciones**

#### **1. Error 500 - Internal Server Error**
```bash
# Verificar logs
heroku logs --tail  # Para Heroku
sudo tail -f /var/log/djangoapp02.log  # Para DigitalOcean

# Verificar configuración
python manage.py check --deploy
```

**Causas comunes:**
- SECRET_KEY no configurada
- DEBUG=True en producción
- Archivos estáticos no encontrados
- Variables de entorno incorrectas

#### **2. Archivos Estáticos No Cargan**
```bash
# Verificar configuración de WhiteNoise
# En settings.py:
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Debe estar aquí
    # ... otros middlewares
]

# Re-colectar archivos estáticos
python manage.py collectstatic --clear --noinput
```

#### **3. Error de Base de Datos**
```bash
# Recrear base de datos
rm db.sqlite3
python manage.py migrate

# Para PostgreSQL en Heroku
heroku pg:reset DATABASE_URL
heroku run python manage.py migrate
```

#### **4. Error de Memoria en Heroku**
```bash
# Verificar uso de memoria
heroku ps
heroku logs --tail | grep "Error R14\|Error R15"

# Optimizar configuración de Gunicorn
# En Procfile:
web: gunicorn lab02.wsgi:application --bind 0.0.0.0:$PORT --workers 1 --max-requests 1000
```

#### **5. Timeout en Requests**
```bash
# Aumentar timeout en Procfile
web: gunicorn lab02.wsgi:application --bind 0.0.0.0:$PORT --timeout 120

# Para Nginx en DigitalOcean
# En /etc/nginx/sites-available/djangoapp02:
location / {
    proxy_read_timeout 300;
    proxy_connect_timeout 300;
    proxy_send_timeout 300;
    include proxy_params;
    proxy_pass http://127.0.0.1:8001;
}
```

### **Comandos de Diagnóstico**

#### **Verificación de Salud:**
```bash
# Verificar que Django puede importar todo correctamente
python manage.py check

# Verificar configuración para producción
python manage.py check --deploy

# Verificar que las URLs están configuradas
python manage.py show_urls  # Si tienes django-extensions

# Verificar archivos estáticos
python manage.py findstatic css/style.css

# Verificar base de datos
python manage.py dbshell
```

#### **Testing en Producción:**
```bash
# Test de conectividad
curl -I https://tu-calculadora.com

# Test de APIs específicas
curl -X POST https://tu-calculadora.com/operaciones/ -d "numero1=2&numero2=3&operacion=suma"

# Test de archivos estáticos
curl -I https://tu-calculadora.com/static/css/style.css

# Test de tiempo de respuesta
time curl https://tu-calculadora.com
```

---

## ✅ CHECKLIST DE DEPLOYMENT

### **Pre-Deployment:**
- [ ] Requirements.txt actualizado
- [ ] Variables de entorno configuradas
- [ ] Settings divididos (local/production)
- [ ] Archivos estáticos colectados
- [ ] Migraciones aplicadas
- [ ] Tests pasando localmente
- [ ] .gitignore configurado

### **Durante Deployment:**
- [ ] Repositorio actualizado
- [ ] Variables de entorno en el servidor
- [ ] Dependencias instaladas
- [ ] Base de datos migrada
- [ ] Archivos estáticos servidos
- [ ] Servicios reiniciados

### **Post-Deployment:**
- [ ] Sitio accesible públicamente
- [ ] Todas las páginas cargan
- [ ] Funcionalidades operativas
- [ ] HTTPS configurado
- [ ] Dominio personalizado (opcional)
- [ ] Monitoreo configurado
- [ ] Backups automatizados

---

## 🎯 CONCLUSIÓN

**¡Tu aplicación Django Lab02 está lista para producción!**

**Opciones de Deployment:**
- 🆓 **Heroku Free Tier** - Perfecto para demos y portfolios
- 💰 **DigitalOcean Droplet** - Control completo, $5/mes
- ⚡ **Vercel** - Serverless, ideal para aplicaciones simples
- 🏢 **AWS/GCP** - Escalabilidad empresarial

**URLs de Ejemplo:**
- 🔥 Heroku: `https://calculadora-django-lab02.herokuapp.com`
- 🌊 DigitalOcean: `https://calculadora.tu-dominio.com`
- ⚡ Vercel: `https://calculadora-django.vercel.app`

**¡Tu calculadora científica Django está lista para impresionar al mundo!** 🚀

---

*Guía de deployment creada para hacer tu proyecto accesible globalmente*
*Agosto 2025 - Production Ready*
