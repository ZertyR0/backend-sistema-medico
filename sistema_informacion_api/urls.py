"""sistema_medico_api URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from sistema_informacion_api.views import bootstrap
from sistema_informacion_api.views import users
from sistema_informacion_api.views import auth

urlpatterns = [
    # Version
    path('bootstrap/version', bootstrap.VersionView.as_view()),
    
    # Autenticación
    path('token/', auth.CustomAuthToken.as_view()),
    path('logout/', auth.Logout.as_view()),
    
    # ==== RUTAS PÚBLICAS ====
    # Solo registro de pacientes disponible públicamente
    path('registro-paciente/', users.PacienteView.as_view()),  # POST para registro público
    
    # ==== RUTAS ADMINISTRATIVAS (requieren autenticación) ====
    # Administradores (solo para consulta, no creación)
    path('admin/administradores/', users.AdministradorView.as_view()),  # GET solamente
    path('admin/lista-administradores/', users.AdministradorAll.as_view()),
    path('admin/administradores-edit/', users.AdministradorViewEdit.as_view()),
    
    # Doctores (solo admin puede crear/gestionar)
    path('admin/doctores/', users.DoctorView.as_view()),
    path('admin/lista-doctores/', users.DoctorAll.as_view()),
    path('admin/doctores-edit/', users.DoctorViewEdit.as_view()),
    
    # Recepcionistas (solo admin puede crear/gestionar)
    path('admin/recepcionistas/', users.RecepcionistaView.as_view()),
    path('admin/lista-recepcionistas/', users.RecepcionistaAll.as_view()),
    path('admin/recepcionistas-edit/', users.RecepcionistaViewEdit.as_view()),
    
    # Pacientes (gestión administrativa)
    path('admin/pacientes/', users.PacienteView.as_view()),  # GET para admin
    path('admin/lista-pacientes/', users.PacienteAll.as_view()),
    path('admin/pacientes-edit/', users.PacienteViewEdit.as_view()),
    
    # Niños (gestión administrativa)
    path('admin/ninos/', users.NinoView.as_view()),
    path('admin/lista-ninos/', users.NinoAll.as_view()),
    path('admin/ninos-edit/', users.NinoViewEdit.as_view()),
    
    # ==== RUTAS PARA PACIENTES AUTENTICADOS ====
    # Gestión de niños por el propio paciente
    path('mis-ninos/', users.NinoAll.as_view()),  # GET - listar niños del paciente
    path('agregar-nino/', users.NinoView.as_view()),  # POST - agregar niño
    path('editar-nino/', users.NinoViewEdit.as_view()),  # PUT/DELETE - editar/eliminar niño
]
