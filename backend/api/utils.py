import requests
from django.conf import settings
from supabase import create_client

def get_supabase_user(access_token: str):
    """
    Valida token en Supabase: GET {SUPABASE_URL}/auth/v1/user
    Devuelve dict de user o None.
    """
    if not access_token:
        return None
    url = f"{settings.SUPABASE_URL}/auth/v1/user"
    headers = {"Authorization": f"Bearer {access_token}"}
    try:
        r = requests.get(url, headers=headers, timeout=5)
        if r.status_code == 200:
            return r.json()
    except requests.RequestException:
        pass
    return None

def get_supabase_client(use_service_role: bool = False):
    """
    Devuelve cliente supabase-py. Por defecto usa service role si está disponible.
    """
    key = settings.SUPABASE_SERVICE_ROLE_KEY if use_service_role and settings.SUPABASE_SERVICE_ROLE_KEY else settings.SUPABASE_ANON_KEY
    return create_client(settings.SUPABASE_URL, key)
