# Migración del Esquema Académico a Sistema Médico

## Resumen de Cambios Realizados

### 1. Modelos Actualizados (`models.py`)

**ANTES:** Sistema académico con Alumnos, Maestros y Administradores
**AHORA:** Sistema médico con 4 tipos de usuarios:

#### Nuevos Modelos:

1. **Administrador**
   - Campos: user (OneToOne), telefono, creation, update
   - Relación uno a uno con User de Django

2. **Doctor**
   - Campos: user (OneToOne), telefono, cedula_profesional (único), especialidad, creation, update
   - Relación uno a uno con User de Django

3. **Recepcionista**
   - Campos: user (OneToOne), telefono, turno (matutino/vespertino/nocturno), creation, update
   - Relación uno a uno con User de Django

4. **Nino**
   - Campos: nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo (M/F), alergias, creation, update
   - Modelo independiente para almacenar datos del niño

5. **Paciente**
   - Campos: user (OneToOne), apellido_paterno, apellido_materno, telefono, nino (OneToOne), creation, update
   - Relación uno a uno con User y Nino

### 2. Serializadores Actualizados (`serializers.py`)

**Nuevos Serializadores:**

1. **Serializadores de Lectura:**
   - `NinoSerializer`
   - `AdministradorSerializer`
   - `DoctorSerializer`
   - `RecepcionistaSerializer`
   - `PacienteSerializer`

2. **Serializadores para Creación:**
   - `CrearAdministradorSerializer`
   - `CrearDoctorSerializer`
   - `CrearRecepcionistaSerializer`
   - `CrearPacienteSerializer`

3. **Serializadores Completos (con depth=1):**
   - `AdministradorCompletoSerializer`
   - `DoctorCompletoSerializer`
   - `RecepcionistaCompletoSerializer`
   - `PacienteCompletoSerializer`

### 3. Vistas Actualizadas (`views/users.py`)

**Nuevas Vistas por Tipo de Usuario:**

#### Para Administrador:
- `AdministradorAll` - Listar todos
- `AdministradorView` - GET (obtener por ID), POST (crear)
- `AdministradorViewEdit` - PUT (editar), DELETE (eliminar)

#### Para Doctor:
- `DoctorAll` - Listar todos
- `DoctorView` - GET (obtener por ID), POST (crear)
- `DoctorViewEdit` - PUT (editar), DELETE (eliminar)

#### Para Recepcionista:
- `RecepcionistaAll` - Listar todos
- `RecepcionistaView` - GET (obtener por ID), POST (crear)
- `RecepcionistaViewEdit` - PUT (editar), DELETE (eliminar)

#### Para Paciente:
- `PacienteAll` - Listar todos
- `PacienteView` - GET (obtener por ID), POST (crear)
- `PacienteViewEdit` - PUT (editar), DELETE (eliminar)

#### Para Niño:
- `NinoAll` - Listar todos
- `NinoView` - GET (obtener por ID)
- `NinoViewEdit` - PUT (editar)

### 4. URLs Actualizadas (`urls.py`)

**Nuevas URLs:**

```python
# Administradores
path('administradores/', users.AdministradorView.as_view()),
path('lista-administradores/', users.AdministradorAll.as_view()),
path('administradores-edit/', users.AdministradorViewEdit.as_view()),

# Doctores
path('doctores/', users.DoctorView.as_view()),
path('lista-doctores/', users.DoctorAll.as_view()),
path('doctores-edit/', users.DoctorViewEdit.as_view()),

# Recepcionistas
path('recepcionistas/', users.RecepcionistaView.as_view()),
path('lista-recepcionistas/', users.RecepcionistaAll.as_view()),
path('recepcionistas-edit/', users.RecepcionistaViewEdit.as_view()),

# Pacientes
path('pacientes/', users.PacienteView.as_view()),
path('lista-pacientes/', users.PacienteAll.as_view()),
path('pacientes-edit/', users.PacienteViewEdit.as_view()),

# Niños
path('ninos/', users.NinoView.as_view()),
path('lista-ninos/', users.NinoAll.as_view()),
path('ninos-edit/', users.NinoViewEdit.as_view()),
```

### 5. Admin Panel Actualizado (`admin.py`)

**Nuevas Configuraciones de Admin:**
- `AdministradorAdmin` - Con campos personalizados y filtros
- `DoctorAdmin` - Con campos específicos de doctor
- `RecepcionistaAdmin` - Con filtros por turno
- `NinoAdmin` - Con cálculo de edad automático
- `PacienteAdmin` - Con información completa del paciente y niño

### 6. Archivos Eliminados

- `views/alumnos.py` - Ya no necesario
- `views/maestros.py` - Ya no necesario

## Estructura de Datos del Paciente

### Campos del Paciente:
- **Nombre:** Se almacena en `User.first_name`
- **Apellido Paterno:** Se almacena en `Paciente.apellido_paterno`
- **Apellido Materno:** Se almacena en `Paciente.apellido_materno`
- **Correo:** Se almacena en `User.email`
- **Contraseña:** Se almacena en `User.password` (encriptada)
- **Teléfono:** Se almacena en `Paciente.telefono`

### Campos del Niño (relacionado con Paciente):
- **Nombre:** `Nino.nombre`
- **Apellido Paterno:** `Nino.apellido_paterno`
- **Apellido Materno:** `Nino.apellido_materno`
- **Fecha de Nacimiento:** `Nino.fecha_nacimiento`
- **Alergias:** `Nino.alergias`
- **Sexo:** `Nino.sexo` (M/F)

## Ejemplo de Uso de la API

### Crear un Paciente:
```json
POST /pacientes/
{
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
}
```

### Crear un Doctor:
```json
POST /doctores/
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

## Próximos Pasos

1. **Ejecutar migraciones de Django:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

2. **Crear superusuario:**
   ```bash
   python manage.py createsuperuser
   ```

3. **Probar las nuevas APIs con herramientas como Postman**

4. **Considerar agregar modelos adicionales:**
   - Citas médicas
   - Historial médico
   - Diagnósticos
   - Tratamientos

El sistema ahora está completamente adaptado para un entorno médico con la estructura de usuarios que solicitaste.
