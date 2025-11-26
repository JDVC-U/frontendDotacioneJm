from rest_framework.permissions import BasePermission
from .utils import get_supabase_user

class IsSupabaseAuthenticated(BasePermission):
    message = "No autorizado - token inválido o inexistente."

    def has_permission(self, request, view):
        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            return False
        
        token = auth.split(" ", 1)[1].strip()
        user = get_supabase_user(token)
        
        if user:
            request.supabase_user = user
            request.supabase_token = token
            request.supabase_role = user.get("user_metadata", {}).get("role", "user")
            return True
        
        return False

class IsAdmin(IsSupabaseAuthenticated):
    message = "Debes ser administrador."

    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False
        return request.supabase_role == "admin"
