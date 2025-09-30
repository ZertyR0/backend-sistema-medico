from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from sistema_informacion_api.models import Administrador
from django.db import transaction

class Command(BaseCommand):
    help = 'Crea el administrador por defecto del sistema médico'

    def add_arguments(self, parser):
        parser.add_argument('--email', type=str, help='Email del administrador (por defecto: admin@clinica.com)')
        parser.add_argument('--password', type=str, help='Contraseña del administrador (por defecto: admin123)')
        parser.add_argument('--telefono', type=str, help='Teléfono del administrador')

    def handle(self, *args, **options):
        email = options.get('email') or 'admin@clinica.com'
        password = options.get('password') or 'admin123'
        telefono = options.get('telefono') or '5555555555'

        # Verificar si ya existe un administrador
        if User.objects.filter(username='admin').exists():
            self.stdout.write(
                self.style.WARNING('El administrador ya existe. Use --reset para recrearlo.')
            )
            return

        try:
            with transaction.atomic():
                # Crear grupo de administrador
                admin_group, created = Group.objects.get_or_create(name='administrador')
                
                # Crear usuario administrador
                admin_user = User.objects.create_user(
                    username='admin',
                    email=email,
                    first_name='Administrador',
                    last_name='Sistema',
                    password=password,
                    is_staff=True,
                    is_superuser=True,
                    is_active=True
                )
                
                # Agregar al grupo
                admin_user.groups.add(admin_group)
                
                # Crear perfil de administrador
                administrador = Administrador.objects.create(
                    user=admin_user,
                    telefono=telefono
                )
                
                self.stdout.write(
                    self.style.SUCCESS(f'Administrador creado exitosamente:')
                )
                self.stdout.write(f'  Username: admin')
                self.stdout.write(f'  Email: {email}')
                self.stdout.write(f'  Password: {password}')
                self.stdout.write(f'  Teléfono: {telefono}')
                self.stdout.write(
                    self.style.WARNING('¡CAMBIA LA CONTRASEÑA DESPUÉS DEL PRIMER LOGIN!')
                )
                
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error al crear el administrador: {str(e)}')
            )
