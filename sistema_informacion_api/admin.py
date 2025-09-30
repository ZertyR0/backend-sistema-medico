from django.contrib import admin
from sistema_informacion_api.models import *

@admin.register(Administrador)
class AdministradorAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_nombre_completo', 'get_email', 'telefono', 'creation')
    list_filter = ('creation',)
    search_fields = ('user__first_name', 'user__last_name', 'user__email', 'telefono')
    readonly_fields = ('creation', 'update')
    
    def get_nombre_completo(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"
    get_nombre_completo.short_description = 'Nombre Completo'
    
    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_nombre_completo', 'get_email', 'cedula_profesional', 'especialidad', 'telefono', 'creation')
    list_filter = ('especialidad', 'creation')
    search_fields = ('user__first_name', 'user__last_name', 'user__email', 'cedula_profesional', 'especialidad')
    readonly_fields = ('creation', 'update')
    
    def get_nombre_completo(self, obj):
        return f"Dr. {obj.user.first_name} {obj.user.last_name}"
    get_nombre_completo.short_description = 'Nombre Completo'
    
    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'

@admin.register(Recepcionista)
class RecepcionistaAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_nombre_completo', 'get_email', 'telefono', 'turno', 'creation')
    list_filter = ('turno', 'creation')
    search_fields = ('user__first_name', 'user__last_name', 'user__email', 'telefono')
    readonly_fields = ('creation', 'update')
    
    def get_nombre_completo(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"
    get_nombre_completo.short_description = 'Nombre Completo'
    
    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'

@admin.register(Nino)
class NinoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_completo', 'get_paciente', 'fecha_nacimiento', 'sexo', 'edad', 'creation')
    list_filter = ('sexo', 'fecha_nacimiento', 'creation', 'paciente')
    search_fields = ('nombre', 'apellido_paterno', 'apellido_materno', 'paciente__user__first_name', 'paciente__apellido_paterno')
    readonly_fields = ('creation', 'update', 'edad')
    
    def get_paciente(self, obj):
        return obj.paciente.nombre_completo
    get_paciente.short_description = 'Paciente'

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_nombre_completo_paciente', 'get_email', 'telefono', 'get_total_ninos', 'get_ninos_nombres', 'creation')
    list_filter = ('creation',)
    search_fields = ('user__first_name', 'apellido_paterno', 'apellido_materno', 'user__email', 'telefono', 'ninos__nombre')
    readonly_fields = ('creation', 'update')
    
    def get_nombre_completo_paciente(self, obj):
        return obj.nombre_completo
    get_nombre_completo_paciente.short_description = 'Paciente'
    
    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'
    
    def get_total_ninos(self, obj):
        return obj.ninos.count()
    get_total_ninos.short_description = 'Total Niños'
    
    def get_ninos_nombres(self, obj):
        nombres = [nino.nombre for nino in obj.ninos.all()[:3]]  # Mostrar máximo 3
        if obj.ninos.count() > 3:
            nombres.append('...')
        return ', '.join(nombres)
    get_ninos_nombres.short_description = 'Niños'
