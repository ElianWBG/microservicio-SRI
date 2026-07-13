from django.conf import settings
from rest_framework.permissions import BasePermission


class ApiKeyRequired(BasePermission):
    """Valida que la petición incluya el header X-Api-Key correcto.
    Si MICRO_API_KEY no está configurado (entorno de dev), permite todo."""

    def has_permission(self, request, view):
        expected = getattr(settings, 'MICRO_API_KEY', '')
        if not expected:
            return True
        return request.headers.get('X-Api-Key', '') == expected
