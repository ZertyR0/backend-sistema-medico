from django.shortcuts import render
from django.db.models import *
from django.db import transaction
from sistema_informacion_api.serializers import *
from sistema_informacion_api.models import *
from rest_framework.authentication import BasicAuthentication, SessionAuthentication, TokenAuthentication
from rest_framework.generics import CreateAPIView, DestroyAPIView, UpdateAPIView
from rest_framework import permissions
from rest_framework import generics
from rest_framework import status
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.reverse import reverse
from rest_framework import viewsets
from django.shortcuts import get_object_or_404
from django.core import serializers
from django.utils.html import strip_tags
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import Group
from django.contrib.auth import get_user_model
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import rest_framework as filters
from datetime import datetime
from django.conf import settings
from django.template.loader import render_to_string
import string
import random
import json

# ======================== ADMINISTRADOR VIEWS ========================

class AdministradorAll(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def get(self, request, *args, **kwargs):
        # Verificar que sea administrador
        if not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo administradores pueden acceder a esta información"}, 403)
            
        administradores = Administrador.objects.filter(user__is_active=1).order_by("id")
        lista = AdministradorCompletoSerializer(administradores, many=True).data
        return Response(lista, 200)

class AdministradorView(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def get(self, request, *args, **kwargs):
        # Verificar que sea administrador
        if not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo administradores pueden acceder a esta información"}, 403)
            
        administrador = get_object_or_404(Administrador, id=request.GET.get("id"))
        administrador = AdministradorSerializer(administrador, many=False).data
        return Response(administrador, 200)
    
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        serializer = CrearAdministradorSerializer(data=request.data)
        if serializer.is_valid():
            # Validar si existe el usuario o email
            email = serializer.validated_data['email']
            username = serializer.validated_data['username']
            
            if User.objects.filter(email=email).exists():
                return Response({"message": f"El email {email} ya está registrado"}, 400)
            
            if User.objects.filter(username=username).exists():
                return Response({"message": f"El username {username} ya está registrado"}, 400)

            # Crear usuario
            user = User.objects.create(
                username=username,
                email=email,
                first_name=serializer.validated_data['first_name'],
                last_name=serializer.validated_data['last_name'],
                is_active=1
            )
            user.set_password(serializer.validated_data['password'])
            user.save()

            # Asignar grupo
            group, created = Group.objects.get_or_create(name='administrador')
            group.user_set.add(user)

            # Crear perfil de administrador
            administrador = Administrador.objects.create(
                user=user,
                telefono=serializer.validated_data.get('telefono', '')
            )

            return Response({"administrador_created_id": administrador.id}, 201)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdministradorViewEdit(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def put(self, request, *args, **kwargs):
        administrador = get_object_or_404(Administrador, id=request.data["id"])
        
        # Actualizar datos del administrador
        administrador.telefono = request.data.get("telefono", administrador.telefono)
        administrador.save()
        
        # Actualizar datos del user
        user = administrador.user
        user.first_name = request.data.get("first_name", user.first_name)
        user.last_name = request.data.get("last_name", user.last_name)
        user.email = request.data.get("email", user.email)
        user.save()
        
        administrador_data = AdministradorSerializer(administrador, many=False).data
        return Response(administrador_data, 200)
    
    def delete(self, request, *args, **kwargs):
        administrador = get_object_or_404(Administrador, id=request.GET.get("id"))
        try:
            administrador.user.delete()
            return Response({"details": "Administrador eliminado"}, 200)
        except Exception as e:
            return Response({"details": "Error al eliminar administrador"}, 400)

# ======================== DOCTOR VIEWS ========================

class DoctorAll(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    def get(self, request, *args, **kwargs):
        doctores = Doctor.objects.filter(user__is_active=1).order_by("id")
        lista = DoctorCompletoSerializer(doctores, many=True).data
        return Response(lista, 200)

class DoctorView(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def get(self, request, *args, **kwargs):
        # Verificar que sea administrador
        if not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo administradores pueden acceder a esta información"}, 403)
            
        doctor = get_object_or_404(Doctor, id=request.GET.get("id"))
        doctor = DoctorSerializer(doctor, many=False).data
        return Response(doctor, 200)
    
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        # Verificar que sea administrador
        if not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo administradores pueden crear doctores"}, 403)
        serializer = CrearDoctorSerializer(data=request.data)
        if serializer.is_valid():
            # Validar si existe el usuario o email
            email = serializer.validated_data['email']
            username = serializer.validated_data['username']
            
            if User.objects.filter(email=email).exists():
                return Response({"message": f"El email {email} ya está registrado"}, 400)
            
            if User.objects.filter(username=username).exists():
                return Response({"message": f"El username {username} ya está registrado"}, 400)

            # Validar cédula profesional única
            cedula = serializer.validated_data.get('cedula_profesional')
            if cedula and Doctor.objects.filter(cedula_profesional=cedula).exists():
                return Response({"message": f"La cédula profesional {cedula} ya está registrada"}, 400)

            # Crear usuario
            user = User.objects.create(
                username=username,
                email=email,
                first_name=serializer.validated_data['first_name'],
                last_name=serializer.validated_data['last_name'],
                is_active=1
            )
            user.set_password(serializer.validated_data['password'])
            user.save()

            # Asignar grupo
            group, created = Group.objects.get_or_create(name='doctor')
            group.user_set.add(user)

            # Crear perfil de doctor
            doctor = Doctor.objects.create(
                user=user,
                telefono=serializer.validated_data.get('telefono', ''),
                cedula_profesional=cedula,
                especialidad=serializer.validated_data.get('especialidad', '')
            )

            return Response({"doctor_created_id": doctor.id}, 201)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DoctorViewEdit(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def put(self, request, *args, **kwargs):
        doctor = get_object_or_404(Doctor, id=request.data["id"])
        
        # Actualizar datos del doctor
        doctor.telefono = request.data.get("telefono", doctor.telefono)
        doctor.cedula_profesional = request.data.get("cedula_profesional", doctor.cedula_profesional)
        doctor.especialidad = request.data.get("especialidad", doctor.especialidad)
        doctor.save()
        
        # Actualizar datos del user
        user = doctor.user
        user.first_name = request.data.get("first_name", user.first_name)
        user.last_name = request.data.get("last_name", user.last_name)
        user.email = request.data.get("email", user.email)
        user.save()
        
        doctor_data = DoctorSerializer(doctor, many=False).data
        return Response(doctor_data, 200)
    
    def delete(self, request, *args, **kwargs):
        doctor = get_object_or_404(Doctor, id=request.GET.get("id"))
        try:
            doctor.user.delete()
            return Response({"details": "Doctor eliminado"}, 200)
        except Exception as e:
            return Response({"details": "Error al eliminar doctor"}, 400)

# ======================== RECEPCIONISTA VIEWS ========================

class RecepcionistaAll(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    def get(self, request, *args, **kwargs):
        recepcionistas = Recepcionista.objects.filter(user__is_active=1).order_by("id")
        lista = RecepcionistaCompletoSerializer(recepcionistas, many=True).data
        return Response(lista, 200)

class RecepcionistaView(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def get(self, request, *args, **kwargs):
        # Verificar que sea administrador
        if not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo administradores pueden acceder a esta información"}, 403)
            
        recepcionista = get_object_or_404(Recepcionista, id=request.GET.get("id"))
        recepcionista = RecepcionistaSerializer(recepcionista, many=False).data
        return Response(recepcionista, 200)
    
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        # Verificar que sea administrador
        if not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo administradores pueden crear recepcionistas"}, 403)
        serializer = CrearRecepcionistaSerializer(data=request.data)
        if serializer.is_valid():
            # Validar si existe el usuario o email
            email = serializer.validated_data['email']
            username = serializer.validated_data['username']
            
            if User.objects.filter(email=email).exists():
                return Response({"message": f"El email {email} ya está registrado"}, 400)
            
            if User.objects.filter(username=username).exists():
                return Response({"message": f"El username {username} ya está registrado"}, 400)

            # Crear usuario
            user = User.objects.create(
                username=username,
                email=email,
                first_name=serializer.validated_data['first_name'],
                last_name=serializer.validated_data['last_name'],
                is_active=1
            )
            user.set_password(serializer.validated_data['password'])
            user.save()

            # Asignar grupo
            group, created = Group.objects.get_or_create(name='recepcionista')
            group.user_set.add(user)

            # Crear perfil de recepcionista
            recepcionista = Recepcionista.objects.create(
                user=user,
                telefono=serializer.validated_data.get('telefono', ''),
                turno=serializer.validated_data.get('turno', '')
            )

            return Response({"recepcionista_created_id": recepcionista.id}, 201)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RecepcionistaViewEdit(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def put(self, request, *args, **kwargs):
        recepcionista = get_object_or_404(Recepcionista, id=request.data["id"])
        
        # Actualizar datos del recepcionista
        recepcionista.telefono = request.data.get("telefono", recepcionista.telefono)
        recepcionista.turno = request.data.get("turno", recepcionista.turno)
        recepcionista.save()
        
        # Actualizar datos del user
        user = recepcionista.user
        user.first_name = request.data.get("first_name", user.first_name)
        user.last_name = request.data.get("last_name", user.last_name)
        user.email = request.data.get("email", user.email)
        user.save()
        
        recepcionista_data = RecepcionistaSerializer(recepcionista, many=False).data
        return Response(recepcionista_data, 200)
    
    def delete(self, request, *args, **kwargs):
        recepcionista = get_object_or_404(Recepcionista, id=request.GET.get("id"))
        try:
            recepcionista.user.delete()
            return Response({"details": "Recepcionista eliminado"}, 200)
        except Exception as e:
            return Response({"details": "Error al eliminar recepcionista"}, 400)

# ======================== PACIENTE VIEWS ========================

class PacienteAll(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    def get(self, request, *args, **kwargs):
        pacientes = Paciente.objects.filter(user__is_active=1).order_by("id")
        lista = PacienteCompletoSerializer(pacientes, many=True).data
        return Response(lista, 200)

class PacienteView(generics.CreateAPIView):
    # NO requiere autenticación para POST (registro público)
    # Requiere autenticación para GET (solo admin)
    
    def get(self, request, *args, **kwargs):
        # Solo administradores pueden consultar pacientes
        if not request.user.is_authenticated or not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo administradores pueden acceder a esta información"}, 403)
            
        paciente = get_object_or_404(Paciente, id=request.GET.get("id"))
        paciente = PacienteSerializer(paciente, many=False).data
        return Response(paciente, 200)
    
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        # Registro público de pacientes - NO requiere autenticación
        serializer = CrearPacienteSerializer(data=request.data)
        if serializer.is_valid():
            # Validar si existe el usuario o email
            email = serializer.validated_data['email']
            username = serializer.validated_data['username']
            
            if User.objects.filter(email=email).exists():
                return Response({"message": f"El email {email} ya está registrado"}, 400)
            
            if User.objects.filter(username=username).exists():
                return Response({"message": f"El username {username} ya está registrado"}, 400)

            # Crear usuario
            user = User.objects.create(
                username=username,
                email=email,
                first_name=serializer.validated_data['first_name'],
                last_name='',  # El apellido se guarda en el modelo Paciente
                is_active=1
            )
            user.set_password(serializer.validated_data['password'])
            user.save()

            # Asignar grupo
            group, created = Group.objects.get_or_create(name='paciente')
            group.user_set.add(user)

            # Crear perfil de paciente
            paciente = Paciente.objects.create(
                user=user,
                apellido_paterno=serializer.validated_data['apellido_paterno'],
                apellido_materno=serializer.validated_data.get('apellido_materno', ''),
                telefono=serializer.validated_data['telefono']
            )

            # Crear todos los niños
            ninos_data = serializer.validated_data['ninos']
            ninos_creados = []
            
            for nino_data in ninos_data:
                nino = Nino.objects.create(
                    paciente=paciente,
                    nombre=nino_data['nombre'],
                    apellido_paterno=nino_data['apellido_paterno'],
                    apellido_materno=nino_data.get('apellido_materno', ''),
                    fecha_nacimiento=nino_data['fecha_nacimiento'],
                    sexo=nino_data['sexo'],
                    alergias=nino_data.get('alergias', '')
                )
                ninos_creados.append(nino.id)

            return Response({
                "paciente_created_id": paciente.id,
                "ninos_created_ids": ninos_creados,
                "total_ninos": len(ninos_creados),
                "message": f"Paciente registrado exitosamente con {len(ninos_creados)} niño{'s' if len(ninos_creados) > 1 else ''}"
            }, 201)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PacienteViewEdit(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def put(self, request, *args, **kwargs):
        paciente = get_object_or_404(Paciente, id=request.data["id"])
        
        # Actualizar datos del paciente
        paciente.apellido_paterno = request.data.get("apellido_paterno", paciente.apellido_paterno)
        paciente.apellido_materno = request.data.get("apellido_materno", paciente.apellido_materno)
        paciente.telefono = request.data.get("telefono", paciente.telefono)
        paciente.save()
        
        # Actualizar datos del user
        user = paciente.user
        user.first_name = request.data.get("first_name", user.first_name)
        user.email = request.data.get("email", user.email)
        user.save()
        
        paciente_data = PacienteSerializer(paciente, many=False).data
        return Response(paciente_data, 200)
    
    def delete(self, request, *args, **kwargs):
        paciente = get_object_or_404(Paciente, id=request.GET.get("id"))
        try:
            # Los niños se eliminan automáticamente por la relación CASCADE
            paciente.user.delete()  # Esto eliminará el paciente en cascada
            return Response({"details": "Paciente y todos sus niños eliminados"}, 200)
        except Exception as e:
            return Response({"details": "Error al eliminar paciente"}, 400)

# ======================== NIÑO VIEWS ========================

class NinoAll(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    def get(self, request, *args, **kwargs):
        # Filtrar por paciente si se proporciona
        paciente_id = request.GET.get("paciente_id")
        if paciente_id:
            ninos = Nino.objects.filter(paciente_id=paciente_id).order_by("id")
        else:
            ninos = Nino.objects.all().order_by("id")
        
        lista = NinoSerializer(ninos, many=True).data
        return Response(lista, 200)

class NinoView(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def get(self, request, *args, **kwargs):
        nino = get_object_or_404(Nino, id=request.GET.get("id"))
        nino = NinoSerializer(nino, many=False).data
        return Response(nino, 200)
    
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        """Agregar un nuevo niño a un paciente existente"""
        # Verificar que sea el mismo paciente o un administrador
        paciente_id = request.data.get("paciente_id")
        if not paciente_id:
            return Response({"error": "paciente_id es requerido"}, 400)
        
        paciente = get_object_or_404(Paciente, id=paciente_id)
        
        # Verificar permisos: solo el mismo paciente o admin puede agregar niños
        if request.user != paciente.user and not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo el paciente o un administrador puede agregar niños"}, 403)
        
        serializer = CrearNinoSerializer(data=request.data)
        if serializer.is_valid():
            # Verificar límite de niños (máximo 10)
            if paciente.ninos.count() >= 10:
                return Response({"error": "No puede registrar más de 10 niños"}, 400)
            
            nino = Nino.objects.create(
                paciente=paciente,
                nombre=serializer.validated_data['nombre'],
                apellido_paterno=serializer.validated_data['apellido_paterno'],
                apellido_materno=serializer.validated_data.get('apellido_materno', ''),
                fecha_nacimiento=serializer.validated_data['fecha_nacimiento'],
                sexo=serializer.validated_data['sexo'],
                alergias=serializer.validated_data.get('alergias', '')
            )
            
            return Response({
                "nino_created_id": nino.id,
                "message": f"Niño {nino.nombre_completo} agregado exitosamente"
            }, 201)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class NinoViewEdit(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def put(self, request, *args, **kwargs):
        nino = get_object_or_404(Nino, id=request.data["id"])
        
        # Verificar permisos: solo el paciente dueño o admin puede editar
        if request.user != nino.paciente.user and not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo el paciente o un administrador puede editar este niño"}, 403)
        
        # Actualizar datos del niño
        nino.nombre = request.data.get("nombre", nino.nombre)
        nino.apellido_paterno = request.data.get("apellido_paterno", nino.apellido_paterno)
        nino.apellido_materno = request.data.get("apellido_materno", nino.apellido_materno)
        nino.fecha_nacimiento = request.data.get("fecha_nacimiento", nino.fecha_nacimiento)
        nino.sexo = request.data.get("sexo", nino.sexo)
        nino.alergias = request.data.get("alergias", nino.alergias)
        nino.save()
        
        nino_data = NinoSerializer(nino, many=False).data
        return Response(nino_data, 200)
    
    def delete(self, request, *args, **kwargs):
        nino = get_object_or_404(Nino, id=request.GET.get("id"))
        
        # Verificar permisos
        if request.user != nino.paciente.user and not request.user.groups.filter(name='administrador').exists():
            return Response({"error": "Solo el paciente o un administrador puede eliminar este niño"}, 403)
        
        # Verificar que no sea el único niño
        if nino.paciente.ninos.count() <= 1:
            return Response({"error": "No puede eliminar el único niño registrado. Debe tener al menos un niño."}, 400)
        
        try:
            nombre_completo = nino.nombre_completo
            nino.delete()
            return Response({"details": f"Niño {nombre_completo} eliminado exitosamente"}, 200)
        except Exception as e:
            return Response({"details": "Error al eliminar niño"}, 400)
