from django.urls import path
from .views import ProfileView, ProductsView, TransactionsView, InvoicesView

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("products/", ProductsView.as_view(), name="products"),
    path("transactions/", TransactionsView.as_view(), name="transactions"),
    path("invoices/", InvoicesView.as_view(), name="invoices"),
]
