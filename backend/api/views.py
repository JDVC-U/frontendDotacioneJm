from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from .utils import get_supabase_client
from .authentication import IsSupabaseAuthenticated

# ---- PROFILE ----
class ProfileView(APIView):
    permission_classes = [IsSupabaseAuthenticated]

    def get(self, request):
        # request.supabase_user viene del permiso
        return Response({"user": request.supabase_user}, status=status.HTTP_200_OK)

# ---- PRODUCTS ----
class ProductsView(APIView):
    permission_classes = [IsSupabaseAuthenticated]

    def post(self, request):
        if request.supabase_role != "admin":
            return Response({"error": "Solo admin puede crear productos"}, status=403)

    def get(self, request):
        supabase = get_supabase_client(use_service_role=False)
        res = supabase.table("products").select("*").execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response({"products": res.data}, status=status.HTTP_200_OK)

    def post(self, request):
        # crear producto (requiere service role para ciertas reglas)
        supabase = get_supabase_client(use_service_role=True)
        payload = request.data
        res = supabase.table("products").insert(payload).execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"created": res.data}, status=status.HTTP_201_CREATED)

    def put(self, request):
        # espera payload con {"id":..., campos...}
        supabase = get_supabase_client(use_service_role=True)
        payload = request.data
        if "id" not in payload:
            return Response({"error": "Missing id"}, status=status.HTTP_400_BAD_REQUEST)
        _id = payload.pop("id")
        res = supabase.table("products").update(payload).eq("id", _id).execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"updated": res.data}, status=status.HTTP_200_OK)

    def delete(self, request):
        # espera ?id=...
        supabase = get_supabase_client(use_service_role=True)
        pid = request.query_params.get("id")
        if not pid:
            return Response({"error": "Missing id param"}, status=status.HTTP_400_BAD_REQUEST)
        res = supabase.table("products").delete().eq("id", pid).execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"deleted": res.data}, status=status.HTTP_200_OK)

# ---- TRANSACTIONS ----
class TransactionsView(APIView):
    permission_classes = [IsSupabaseAuthenticated]

    def get(self, request):
        supabase = get_supabase_client(use_service_role=False)
        res = supabase.table("transactions").select("*").execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response({"transactions": res.data}, status=status.HTTP_200_OK)

    def post(self, request):
        supabase = get_supabase_client(use_service_role=True)
        payload = request.data
        res = supabase.table("transactions").insert(payload).execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"created": res.data}, status=status.HTTP_201_CREATED)

# ---- INVOICES ----
class InvoicesView(APIView):
    permission_classes = [IsSupabaseAuthenticated]

    def get(self, request):
        supabase = get_supabase_client(use_service_role=False)
        res = supabase.table("invoices").select("*").execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response({"invoices": res.data}, status=status.HTTP_200_OK)

    def post(self, request):
        supabase = get_supabase_client(use_service_role=True)
        payload = request.data
        res = supabase.table("invoices").insert(payload).execute()
        if res.error:
            return Response({"error": str(res.error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"created": res.data}, status=status.HTTP_201_CREATED)
