# Registro de Pacientes con Múltiples Niños

## Cambios Implementados

### ✅ **Modelo actualizado:**
- **Nino** ahora tiene una relación `ForeignKey` con `Paciente`
- **Paciente** puede tener múltiples niños a través del `related_name='ninos'`
- Se eliminó la relación `OneToOne` entre Paciente y Niño

### ✅ **Nuevas funcionalidades:**
- Un paciente puede registrar múltiples niños (hasta 10)
- Cada niño tiene su propia información completa
- Validaciones para asegurar al menos 1 niño por paciente
- Permisos para que solo el paciente o admin gestione los niños

---

## Ejemplos de Uso de la API

### 1. Registro de Paciente con Múltiples Niños (Público)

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
    "ninos": [
      {
        "nombre": "Juan",
        "apellido_paterno": "García", 
        "apellido_materno": "López",
        "fecha_nacimiento": "2018-05-15",
        "sexo": "M",
        "alergias": "Alergia a cacahuates"
      },
      {
        "nombre": "Ana",
        "apellido_paterno": "García",
        "apellido_materno": "López", 
        "fecha_nacimiento": "2020-08-22",
        "sexo": "F",
        "alergias": "Ninguna conocida"
      },
      {
        "nombre": "Carlos",
        "apellido_paterno": "García",
        "apellido_materno": "López",
        "fecha_nacimiento": "2016-01-10", 
        "sexo": "M",
        "alergias": "Alergia al polen"
      }
    ]
  }'
```

**Respuesta esperada:**
```json
{
  "paciente_created_id": 1,
  "ninos_created_ids": [1, 2, 3],
  "total_ninos": 3,
  "message": "Paciente registrado exitosamente con 3 niños"
}
```

### 2. Agregar un Niño Adicional (Paciente Autenticado)

```bash
curl -X POST http://localhost:8000/agregar-nino/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN_DEL_PACIENTE" \
  -d '{
    "paciente_id": 1,
    "nombre": "Sofia",
    "apellido_paterno": "García",
    "apellido_materno": "López",
    "fecha_nacimiento": "2022-03-12",
    "sexo": "F", 
    "alergias": "Intolerancia a la lactosa"
  }'
```

### 3. Listar Niños de un Paciente (Admin o Mismo Paciente)

```bash
# Como administrador - ver todos los niños
curl -X GET "http://localhost:8000/admin/lista-ninos/" \
  -H "Authorization: Bearer TOKEN_ADMIN"

# Como paciente - ver solo sus niños  
curl -X GET "http://localhost:8000/mis-ninos/?paciente_id=1" \
  -H "Authorization: Bearer TOKEN_PACIENTE"
```

### 4. Editar Información de un Niño

```bash
curl -X PUT http://localhost:8000/editar-nino/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN_PACIENTE" \
  -d '{
    "id": 2,
    "nombre": "Ana María",
    "apellido_paterno": "García",
    "apellido_materno": "López",
    "fecha_nacimiento": "2020-08-22", 
    "sexo": "F",
    "alergias": "Alergia a fresas"
  }'
```

### 5. Eliminar un Niño (Solo si tiene más de uno)

```bash
curl -X DELETE "http://localhost:8000/editar-nino/?id=3" \
  -H "Authorization: Bearer TOKEN_PACIENTE"
```

---

## Estructura del Formulario Frontend

Para implementar el formulario como en tu imagen, necesitarías:

### HTML/JavaScript sugerido:

```html
<form id="registroPaciente">
  <!-- Datos del Paciente -->
  <input name="first_name" placeholder="Ingresa tu nombre" required>
  <input name="apellido_paterno" placeholder="Ingresa tu apellido paterno" required>
  <input name="apellido_materno" placeholder="Ingresa tu apellido materno">
  <input type="email" name="email" placeholder="Ingresa tu correo electrónico" required>
  <input name="username" placeholder="Nombre de usuario" required>
  <input type="password" name="password" placeholder="Ingresa tu contraseña" required>
  <input name="telefono" placeholder="Ingresa tu número de teléfono" required>
  
  <!-- Sección de Niños -->
  <div id="informacion-hijos">
    <h3>Información de tus hijos</h3>
    <div id="ninos-container">
      <!-- Primer niño (siempre visible) -->
      <div class="nino-form" data-index="0">
        <input name="ninos[0][nombre]" placeholder="Ingresa su nombre" required>
        <input name="ninos[0][apellido_paterno]" placeholder="Ingresa su apellido paterno" required>
        <input name="ninos[0][apellido_materno]" placeholder="Ingresa su apellido materno">
        <input type="date" name="ninos[0][fecha_nacimiento]" required>
        <select name="ninos[0][sexo]" required>
          <option value="">Seleccionar sexo</option>
          <option value="M">Masculino</option>
          <option value="F">Femenino</option>
        </select>
        <textarea name="ninos[0][alergias]" placeholder="Ingresa sus alergias"></textarea>
      </div>
    </div>
    
    <button type="button" id="agregar-hijo">+ Agregar hijo</button>
  </div>
  
  <button type="submit">Registrarse</button>
</form>

<script>
let ninoIndex = 1;

document.getElementById('agregar-hijo').addEventListener('click', function() {
  if (ninoIndex >= 10) {
    alert('Máximo 10 niños permitidos');
    return;
  }
  
  const container = document.getElementById('ninos-container');
  const ninoForm = document.querySelector('.nino-form').cloneNode(true);
  
  // Actualizar los names de los inputs
  ninoForm.setAttribute('data-index', ninoIndex);
  ninoForm.querySelectorAll('input, select, textarea').forEach(input => {
    const name = input.name.replace(/\[0\]/, `[${ninoIndex}]`);
    input.name = name;
    input.value = '';
  });
  
  // Agregar botón de eliminar
  const deleteBtn = document.createElement('button');
  deleteBtn.type = 'button';
  deleteBtn.textContent = 'Eliminar';
  deleteBtn.onclick = () => ninoForm.remove();
  ninoForm.appendChild(deleteBtn);
  
  container.appendChild(ninoForm);
  ninoIndex++;
});

document.getElementById('registroPaciente').addEventListener('submit', function(e) {
  e.preventDefault();
  
  const formData = new FormData(this);
  const data = {
    first_name: formData.get('first_name'),
    apellido_paterno: formData.get('apellido_paterno'),
    apellido_materno: formData.get('apellido_materno'),
    email: formData.get('email'),
    username: formData.get('username'),
    password: formData.get('password'),
    telefono: formData.get('telefono'),
    ninos: []
  };
  
  // Recopilar datos de niños
  const ninoForms = document.querySelectorAll('.nino-form');
  ninoForms.forEach((form, index) => {
    const nino = {
      nombre: formData.get(`ninos[${index}][nombre]`),
      apellido_paterno: formData.get(`ninos[${index}][apellido_paterno]`),
      apellido_materno: formData.get(`ninos[${index}][apellido_materno]`),
      fecha_nacimiento: formData.get(`ninos[${index}][fecha_nacimiento]`),
      sexo: formData.get(`ninos[${index}][sexo]`),
      alergias: formData.get(`ninos[${index}][alergias]`)
    };
    
    if (nino.nombre && nino.apellido_paterno && nino.fecha_nacimiento && nino.sexo) {
      data.ninos.push(nino);
    }
  });
  
  // Enviar al backend
  fetch('/registro-paciente/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data)
  })
  .then(response => response.json())
  .then(data => {
    if (data.paciente_created_id) {
      alert(`¡Registro exitoso! ${data.message}`);
      this.reset();
    } else {
      console.error('Error:', data);
    }
  })
  .catch(error => {
    console.error('Error:', error);
  });
});
</script>
```

---

## Validaciones Implementadas

### ✅ **En el Backend:**
- Mínimo 1 niño, máximo 10 niños por paciente
- Validación de campos requeridos para cada niño
- Verificación de permisos para editar/eliminar niños
- No se puede eliminar el único niño de un paciente

### ✅ **Permisos:**
- **Registro público:** Solo registro de pacientes
- **Paciente autenticado:** Puede gestionar solo sus propios niños  
- **Administrador:** Puede gestionar todos los pacientes y niños

### ✅ **URLs Organizadas:**
```
POST /registro-paciente/        # Público - Registro completo
GET  /mis-ninos/               # Paciente - Ver sus niños
POST /agregar-nino/           # Paciente - Agregar niño  
PUT  /editar-nino/            # Paciente - Editar niño
DELETE /editar-nino/          # Paciente - Eliminar niño
GET  /admin/lista-ninos/      # Admin - Ver todos los niños
```

¡El sistema ahora está completamente adaptado para manejar múltiples niños por paciente como requiere tu diseño!
