from django.urls import path

from .views import EmitirFacturaView, FacturaEstadoView, health_check

app_name = "facturacion"

urlpatterns = [
    path("health/", health_check, name="health"),
    path("facturas/", EmitirFacturaView.as_view(), name="emitir"),
    path("facturas/<int:pk>/", FacturaEstadoView.as_view(), name="estado"),
]
