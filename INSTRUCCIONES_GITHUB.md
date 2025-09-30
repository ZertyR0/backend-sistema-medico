# 🚀 Instrucciones para Subir a GitHub

## ✅ **Commit inicial completado**

Ya tienes todo listo en tu repositorio local. Ahora necesitas crear el repositorio en GitHub y conectarlo.

---

## 📋 **Pasos para crear el repositorio en GitHub:**

### 1. **Crear repositorio en GitHub.com:**
1. Ve a https://github.com
2. Haz clic en el botón **"New"** (verde) o el ícono **"+"** 
3. Completa la información:
   - **Repository name:** `sistema-medico-backend`
   - **Description:** `Sistema de gestión médica con API REST - Django + DRF para clínicas pediátricas`
   - **Visibility:** Público o Privado (como prefieras)
   - **NO marques:** "Add a README file" (ya tienes uno)
   - **NO marques:** "Add .gitignore" (ya tienes uno)
   - **NO marques:** "Choose a license" (opcional)

4. Haz clic en **"Create repository"**

### 2. **Conectar y subir desde tu terminal:**

Después de crear el repositorio, GitHub te mostrará instrucciones. Usa estas:

```bash
# Ya hicimos estos pasos:
# git init
# git add .
# git commit -m "Initial commit..."

# Ahora conecta con tu repositorio remoto:
git branch -M main
git remote add origin https://github.com/TU-USUARIO/sistema-medico-backend.git
git push -u origin main
```

**IMPORTANTE:** Reemplaza `TU-USUARIO` con tu nombre de usuario real de GitHub.

### 3. **Comandos exactos para ejecutar:**

```bash
# Verificar que estás en la rama main
git branch

# Si no estás en main, cambiar a main
git branch -M main

# Agregar el repositorio remoto (CAMBIAR TU-USUARIO)
git remote add origin https://github.com/TU-USUARIO/sistema-medico-backend.git

# Subir todo a GitHub
git push -u origin main
```

---

## 🔐 **Si GitHub te pide autenticación:**

### Opción 1: Personal Access Token (Recomendado)
1. Ve a GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token → Selecciona "repo" scope
3. Copia el token
4. En el terminal, usa tu **token** como password

### Opción 2: GitHub CLI (Alternativa)
```bash
# Instalar GitHub CLI si no lo tienes
brew install gh  # macOS
# o
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo gpg --dearmor -o /usr/share/keyrings/githubcli-archive-keyring.gpg

# Autenticarte
gh auth login

# Crear y subir el repositorio automáticamente
gh repo create sistema-medico-backend --public --source=. --remote=origin --push
```

---

## 🎯 **Verificar que se subió correctamente:**

Después de hacer `git push`, deberías ver:
- Tu código en GitHub
- README.md bien formateado
- Todos los archivos del proyecto
- El commit inicial visible

### **URL de tu repositorio será:**
`https://github.com/TU-USUARIO/sistema-medico-backend`

---

## 📝 **Próximos pasos recomendados:**

### 1. **Agregar Topics al repositorio:**
En GitHub, ve a tu repositorio → About → Settings → Topics:
- `django`
- `django-rest-framework`
- `medical-system`
- `api`
- `python`
- `healthcare`
- `pediatrics`

### 2. **Configurar GitHub Pages (opcional):**
Para documentación automática del README

### 3. **Agregar Issues Templates:**
Para que la gente pueda reportar bugs fácilmente

### 4. **Configurar GitHub Actions (futuro):**
Para CI/CD automático

---

## 🆘 **Si tienes problemas:**

1. **Error de autenticación:** Usa Personal Access Token
2. **Repository already exists:** Verifica el nombre o usa otro
3. **Permission denied:** Verifica que tengas permisos en tu cuenta

**¡Ejecuta los comandos y me dices cómo va! 🚀**
