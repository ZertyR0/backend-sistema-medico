# Sistema Médico - Opciones de Configuración

## Tu Requisito:
- **1 Administrador fijo** (no se registra desde la página)
- **El administrador puede registrar doctores y recepcionistas**
- **Solo registro público disponible: PACIENTES**

---

## OPCIÓN 1: Configuración Recomendada (Más Segura)

### Estructura de URLs:

#### URLs Públicas (sin autenticación):
```
POST /registro-paciente/     # Registro público de pacientes
POST /token/                 # Login (para admin, doctores, recepcionistas)
```

#### URLs Administrativas (requieren ser admin):
```
# Gestión de Doctores
POST /admin/doctores/                # Crear doctor (solo admin)
GET  /admin/lista-doctores/          # Listar doctores (solo admin)
PUT  /admin/doctores-edit/           # Editar doctor (solo admin)
DELETE /admin/doctores-edit/         # Eliminar doctor (solo admin)

# Gestión de Recepcionistas
POST /admin/recepcionistas/          # Crear recepcionista (solo admin)
GET  /admin/lista-recepcionistas/    # Listar recepcionistas (solo admin)
PUT  /admin/recepcionistas-edit/     # Editar recepcionista (solo admin)
DELETE /admin/recepcionistas-edit/   # Eliminar recepcionista (solo admin)

# Gestión de Pacientes (vista administrativa)
GET  /admin/lista-pacientes/         # Listar pacientes (solo admin)
PUT  /admin/pacientes-edit/          # Editar paciente (solo admin)
DELETE /admin/pacientes-edit/        # Eliminar paciente (solo admin)
```

### Pasos para configurar:

#### 1. Instalar el Administrador por defecto:
```bash
# Después de hacer las migraciones, ejecutar:
python manage.py crear_admin --email admin@clinica.com --password admin123 --telefono 5555555555
```

#### 2. Datos del Administrador por defecto:
- **Username:** admin
- **Email:** admin@clinica.com  
- **Password:** admin123 (¡Cámbiala después del primer login!)
- **Teléfono:** 5555555555

#### 3. Agregar el middleware de seguridad en `settings.py`:
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'sistema_informacion_api.middleware.AdminOnlyMiddleware',  # ← Agregar esta línea
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

---

## OPCIÓN 2: Configuración Simple (Menos Segura)

Si prefieres algo más simple sin middleware, puedes:

1. **No usar el middleware**
2. **Confiar solo en las validaciones en las vistas**
3. **URLs sin prefijo /admin/**

### URLs simplificadas:
```
POST /registro-paciente/     # Público
POST /token/                 # Login
POST /doctores/              # Solo admin (validado en vista)
POST /recepcionistas/        # Solo admin (validado en vista)
GET  /lista-doctores/        # Solo admin (validado en vista)
GET  /lista-recepcionistas/  # Solo admin (validado en vista)
```

---

## OPCIÓN 3: Usando Fixtures (Alternativa)

Si prefieres cargar el admin automáticamente con las migraciones:

```bash
# Después de las migraciones:
python manage.py loaddata admin_inicial.json
```

---

## Ejemplos de Uso de la API

### 1. Registro de Paciente (Público):
```bash
curl -X POST http://localhost:8000/registro-paciente/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "María",
    "email": "maria@example.com", 
    "username": "maria123",
    "password": "password123",
    "apellido_paterno": "García",
    "apellido_materno": "López", 
    "telefono": "5551234567",
    "nino_nombre": "Juan",
    "nino_apellido_paterno": "García",
    "nino_apellido_materno": "López",
    "nino_fecha_nacimiento": "2018-05-15",
    "nino_sexo": "M",
    "nino_alergias": "Ninguna conocida"
  }'
```

### 2. Login como Admin:
```bash
curl -X POST http://localhost:8000/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

### 3. Crear Doctor (Solo Admin):
```bash
curl -X POST http://localhost:8000/admin/doctores/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TU_TOKEN_AQUI" \
  -d '{
    "first_name": "Dr. Carlos",
    "last_name": "Rodríguez",
    "email": "carlos@example.com",
    "username": "drcarlos", 
    "password": "password123",
    "telefono": "5559876543",
    "cedula_profesional": "12345678",
    "especialidad": "Pediatría"
  }'
```

### 4. Crear Recepcionista (Solo Admin):
```bash
curl -X POST http://localhost:8000/admin/recepcionistas/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TU_TOKEN_AQUI" \
  -d '{
    "first_name": "Ana",
    "last_name": "Martínez", 
    "email": "ana@example.com",
    "username": "anamartinez",
    "password": "password123", 
    "telefono": "5551112222",
    "turno": "matutino"
  }'
```

---

## Recomendación Final:

**Te recomiendo la OPCIÓN 1** porque:
- ✅ Más segura (middleware + validaciones en vistas)
- ✅ URLs claras y organizadas
- ✅ Administrador automático
- ✅ Solo registro público de pacientes
- ✅ Admin puede gestionar doctores y recepcionistas
- ✅ Fácil de mantener

¿Cuál opción prefieres? ¿O necesitas alguna modificación específica?
