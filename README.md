# Sistema Médico - Backend API

Sistema de gestión médica con API REST desarrollado en Django, diseñado para clínicas pediátricas con gestión de pacientes y sus hijos.

## 🏥 Descripción

Este backend proporciona una API completa para un sistema médico que maneja 4 tipos de usuarios:
- **Administrador**: Gestión completa del sistema
- **Doctor**: Acceso a información médica 
- **Recepcionista**: Gestión de turnos y citas
- **Paciente**: Registro y gestión de información de sus hijos

## 🚀 Características Principales

### ✅ **Gestión de Usuarios**
- Sistema de autenticación por tokens
- 4 roles diferenciados con permisos específicos
- Registro público solo para pacientes

### ✅ **Gestión de Pacientes y Niños**
- Un paciente puede registrar múltiples niños (hasta 10)
- Información completa de cada niño: nombre, apellidos, fecha nacimiento, sexo, alergias
- Validaciones de seguridad y permisos

### ✅ **API REST Completa**
- Endpoints organizados por funcionalidad
- Autenticación con Bearer tokens
- Validaciones robustas
- Respuestas JSON estructuradas

## 🛠️ Tecnologías

- **Backend**: Django 4.x + Django REST Framework
- **Base de Datos**: SQLite (desarrollo) / PostgreSQL (producción)
- **Autenticación**: Token-based Authentication
- **Documentación**: Markdown

## 📋 Requisitos

- Python 3.8+
- Django 4.x
- Django REST Framework
- django-cors-headers

## 🔧 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/ZertyR0/backend-sistema-medico.git
cd backend-sistema-medico
```

### 2. Crear entorno virtual
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear administrador por defecto
```bash
python manage.py crear_admin --email admin@clinica.com --password admin123
```

### 6. Ejecutar servidor
```bash
python manage.py runserver
```

El servidor estará disponible en: `http://localhost:8000`

## 📚 Documentación de la API

### 🔐 Autenticación

#### Login
```bash
POST /token/
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}
```

#### Logout
```bash
POST /logout/
Authorization: Bearer <token>
```

### 👥 Usuarios

#### Registro de Paciente (Público)
```bash
POST /registro-paciente/
Content-Type: application/json

{
  "first_name": "María",
  "email": "maria@example.com",
  "username": "maria123",
  "password": "password123",
  "apellido_paterno": "García",
  "apellido_materno": "López",
  "telefono": "5551234567",
  "ninos": [
    {
      "nombre": "Juan",
      "apellido_paterno": "García",
      "apellido_materno": "López",
      "fecha_nacimiento": "2018-05-15",
      "sexo": "M",
      "alergias": "Alergia a cacahuates"
    }
  ]
}
```

#### Crear Doctor (Solo Admin)
```bash
POST /admin/doctores/
Authorization: Bearer <admin-token>
Content-Type: application/json

{
  "first_name": "Dr. Carlos",
  "last_name": "Rodríguez",
  "email": "carlos@example.com",
  "username": "drcarlos",
  "password": "password123",
  "telefono": "5559876543",
  "cedula_profesional": "12345678",
  "especialidad": "Pediatría"
}
```

### 👶 Gestión de Niños

#### Agregar Niño (Paciente Autenticado)
```bash
POST /agregar-nino/
Authorization: Bearer <paciente-token>
Content-Type: application/json

{
  "paciente_id": 1,
  "nombre": "Sofia",
  "apellido_paterno": "García",
  "apellido_materno": "López",
  "fecha_nacimiento": "2022-03-12",
  "sexo": "F",
  "alergias": "Intolerancia a la lactosa"
}
```

#### Listar Niños del Paciente
```bash
GET /mis-ninos/?paciente_id=1
Authorization: Bearer <paciente-token>
```

## 🗂️ Estructura del Proyecto

```
backend-sistema-medico/
├── backend_/
│   ├── models.py              # Modelos de datos
│   ├── serializers.py         # Serializadores DRF
│   ├── views/
│   │   ├── users.py          # Vistas de usuarios
│   │   ├── auth.py           # Autenticación
│   │   └── bootstrap.py      # Utilidades
│   ├── urls.py               # URLs de la API
│   ├── admin.py              # Configuración admin
│   ├── middleware.py         # Middleware personalizado
│   └── management/
│       └── commands/
│           └── crear_admin.py # Comando para crear admin
├── requirements.txt          # Dependencias
├── manage.py                # Gestor Django
├── app.yaml                 # Configuración despliegue
└── README.md               # Este archivo
```

## 📊 Modelos de Datos

### Usuario Base (Django User)
- username, email, first_name, last_name, password

### Administrador
- user (OneToOne), telefono

### Doctor  
- user (OneToOne), telefono, cedula_profesional, especialidad

### Recepcionista
- user (OneToOne), telefono, turno

### Paciente
- user (OneToOne), apellido_paterno, apellido_materno, telefono

### Niño
- paciente (ForeignKey), nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo, alergias

## 🔒 Permisos y Seguridad

### Rutas Públicas
- `POST /registro-paciente/` - Registro de pacientes
- `POST /token/` - Login

### Rutas Administrativas (Solo Admin)
- `/admin/doctores/` - Gestión de doctores
- `/admin/recepcionistas/` - Gestión de recepcionistas  
- `/admin/pacientes/` - Vista administrativa de pacientes

### Rutas de Paciente (Autenticado)
- `/mis-ninos/` - Ver sus niños
- `/agregar-nino/` - Agregar niño
- `/editar-nino/` - Editar/eliminar niños

## 🚀 Despliegue

### Variables de Entorno
```bash
DEBUG=False
SECRET_KEY=tu-secret-key-super-seguro
DATABASE_URL=postgresql://user:pass@host:port/dbname
ALLOWED_HOSTS=tu-dominio.com,www.tu-dominio.com
```

### Google Cloud Platform
El proyecto incluye `app.yaml` para despliegue en App Engine.

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT.

## 👨‍💻 Autor

**Sistema Médico Backend**
- Desarrollado para gestión de clínicas pediátricas
- API REST con Django + DRF

## 🆘 Soporte

Si tienes preguntas o encuentras algún problema:
1. Revisa la documentación
2. Crea un nuevo Issue en GitHub
3. Contacta al equipo de desarrollo

---

⭐ **¡No olvides dar una estrella al proyecto si te fue útil!** ⭐
