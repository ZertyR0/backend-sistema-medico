from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth.models import AbstractUser, User
from django.conf import settings

class BearerTokenAuthentication(TokenAuthentication):
    keyword = u"Bearer"

# Modelo para Administrador
class Administrador(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=False, blank=False)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    creation = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    update = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name = "Administrador"
        verbose_name_plural = "Administradores"

    def __str__(self):
        return f"Admin: {self.user.first_name} {self.user.last_name}"

# Modelo para Doctor
class Doctor(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=False, blank=False)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    cedula_profesional = models.CharField(max_length=50, unique=True, null=True, blank=True)
    especialidad = models.CharField(max_length=100, null=True, blank=True)
    creation = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    update = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctores"

    def __str__(self):
        return f"Dr. {self.user.first_name} {self.user.last_name}"

# Modelo para Recepcionista
class Recepcionista(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=False, blank=False)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    turno = models.CharField(max_length=20, choices=[
        ('matutino', 'Matutino'),
        ('vespertino', 'Vespertino'),
        ('nocturno', 'Nocturno'),
    ], null=True, blank=True)
    creation = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    update = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name = "Recepcionista"
        verbose_name_plural = "Recepcionistas"

    def __str__(self):
        return f"Recepcionista: {self.user.first_name} {self.user.last_name}"

# Modelo para el Niño (hijo del paciente)
class Nino(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    paciente = models.ForeignKey('Paciente', on_delete=models.CASCADE, related_name='ninos', null=False, blank=False)
    nombre = models.CharField(max_length=100, null=False, blank=False)
    apellido_paterno = models.CharField(max_length=100, null=False, blank=False)
    apellido_materno = models.CharField(max_length=100, null=True, blank=True)
    fecha_nacimiento = models.DateField(null=False, blank=False)
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES, null=False, blank=False)
    alergias = models.TextField(null=True, blank=True, help_text="Describir alergias conocidas")
    creation = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    update = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name = "Niño"
        verbose_name_plural = "Niños"

    def __str__(self):
        return f"{self.nombre} {self.apellido_paterno} (Hijo de {self.paciente.nombre_completo})"

    @property
    def nombre_completo(self):
        if self.apellido_materno:
            return f"{self.nombre} {self.apellido_paterno} {self.apellido_materno}"
        return f"{self.nombre} {self.apellido_paterno}"

    @property
    def edad(self):
        """Calcula la edad del niño en años"""
        from datetime import date
        today = date.today()
        return today.year - self.fecha_nacimiento.year - ((today.month, today.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day))

# Modelo para Paciente
class Paciente(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=False, blank=False)
    apellido_paterno = models.CharField(max_length=100, null=False, blank=False)
    apellido_materno = models.CharField(max_length=100, null=True, blank=True)
    telefono = models.CharField(max_length=15, null=False, blank=False)
    creation = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    update = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"

    def __str__(self):
        ninos_count = self.ninos.count()
        if ninos_count > 0:
            return f"Paciente: {self.user.first_name} {self.apellido_paterno} ({ninos_count} niño{'s' if ninos_count > 1 else ''})"
        return f"Paciente: {self.user.first_name} {self.apellido_paterno} (Sin niños registrados)"

    @property
    def nombre_completo(self):
        if self.apellido_materno:
            return f"{self.user.first_name} {self.apellido_paterno} {self.apellido_materno}"
        return f"{self.user.first_name} {self.apellido_paterno}"

    @property
    def lista_ninos(self):
        """Devuelve una lista con los nombres completos de todos los niños"""
        return [nino.nombre_completo for nino in self.ninos.all()]