from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth.models import Group
import re

class AdminOnlyMiddleware(MiddlewareMixin):
    """
    Middleware que restringe el acceso a rutas /admin/ solo a usuarios administradores
    """
    
    def process_request(self, request):
        # Rutas que requieren ser administrador
        admin_patterns = [
            r'^/admin/doctores/',
            r'^/admin/recepcionistas/',
            r'^/admin/administradores/',
            r'^/admin/lista-',
            r'^/admin/.*-edit/',
        ]
        
        # Verificar si la ruta actual requiere permisos de admin
        path = request.path
        for pattern in admin_patterns:
            if re.match(pattern, path):
                # Verificar si el usuario está autenticado
                if not request.user.is_authenticated:
                    return JsonResponse({
                        'error': 'Acceso no autorizado',
                        'message': 'Debe iniciar sesión para acceder a esta función'
                    }, status=401)
                
                # Verificar si el usuario es administrador
                if not request.user.groups.filter(name='administrador').exists():
                    return JsonResponse({
                        'error': 'Permisos insuficientes',
                        'message': 'Solo los administradores pueden acceder a esta función'
                    }, status=403)
                
                break
        
        return None
