from rest_framework import serializers
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from sistema_informacion_api.models import *

class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)
    email = serializers.CharField(required=True)

    class Meta:
        model = User
        fields = ('id', 'first_name', 'last_name', 'email', 'username')

# Serializer para Niño
class NinoSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.CharField(read_only=True)
    edad = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Nino
        fields = '__all__'

# Serializer para crear niño (sin incluir paciente, se asigna automáticamente)
class CrearNinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Nino
        fields = ('nombre', 'apellido_paterno', 'apellido_materno', 'fecha_nacimiento', 'sexo', 'alergias')

# Serializer para Administrador
class AdministradorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Administrador
        fields = '__all__'

# Serializer para Doctor
class DoctorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Doctor
        fields = '__all__'

# Serializer para Recepcionista
class RecepcionistaSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Recepcionista
        fields = '__all__'

# Serializer para Paciente
class PacienteSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    ninos = NinoSerializer(many=True, read_only=True)
    nombre_completo = serializers.CharField(read_only=True)
    lista_ninos = serializers.ListField(read_only=True)
    
    class Meta:
        model = Paciente
        fields = '__all__'

# Serializers para crear usuarios (incluyen datos del User)
class CrearAdministradorSerializer(serializers.ModelSerializer):
    # Campos del User
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)
    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    
    # Campos del Administrador
    telefono = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = Administrador
        fields = ('first_name', 'last_name', 'email', 'username', 'password', 'telefono')

class CrearDoctorSerializer(serializers.ModelSerializer):
    # Campos del User
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)
    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    
    # Campos del Doctor
    telefono = serializers.CharField(required=False, allow_blank=True)
    cedula_profesional = serializers.CharField(required=False, allow_blank=True)
    especialidad = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = Doctor
        fields = ('first_name', 'last_name', 'email', 'username', 'password', 
                 'telefono', 'cedula_profesional', 'especialidad')

class CrearRecepcionistaSerializer(serializers.ModelSerializer):
    # Campos del User
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)
    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    
    # Campos del Recepcionista
    telefono = serializers.CharField(required=False, allow_blank=True)
    turno = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = Recepcionista
        fields = ('first_name', 'last_name', 'email', 'username', 'password', 'telefono', 'turno')

class CrearPacienteSerializer(serializers.ModelSerializer):
    # Campos del User (paciente)
    first_name = serializers.CharField(required=True)  # nombre del paciente
    last_name = serializers.CharField(required=True, write_only=True)  # no se usa en User
    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    
    # Campos adicionales del Paciente
    apellido_paterno = serializers.CharField(required=True)
    apellido_materno = serializers.CharField(required=False, allow_blank=True)
    telefono = serializers.CharField(required=True)
    
    # Lista de niños (puede ser una lista de objetos)
    ninos = CrearNinoSerializer(many=True, required=True, write_only=True)
    
    class Meta:
        model = Paciente
        fields = ('first_name', 'last_name', 'email', 'username', 'password',
                 'apellido_paterno', 'apellido_materno', 'telefono', 'ninos')
    
    def validate_ninos(self, value):
        """Validar que se registre al menos un niño"""
        if not value or len(value) == 0:
            raise serializers.ValidationError("Debe registrar al menos un niño.")
        if len(value) > 10:  # Límite razonable
            raise serializers.ValidationError("No puede registrar más de 10 niños.")
        return value

# Serializers para listados completos con información detallada
class AdministradorCompletoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Administrador
        fields = '__all__'
        depth = 1

class DoctorCompletoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Doctor
        fields = '__all__'
        depth = 1

class RecepcionistaCompletoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Recepcionista
        fields = '__all__'
        depth = 1

class PacienteCompletoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    ninos = NinoSerializer(many=True, read_only=True)
    nombre_completo = serializers.CharField(read_only=True)
    lista_ninos = serializers.ListField(read_only=True)
    
    class Meta:
        model = Paciente
        fields = '__all__'
        depth = 1
