from django.urls import path
from .views_frontend import DashboardIndexView, GestorEquipeView, CentroCustoDetalheView

app_name = "dashboard"

urlpatterns = [
    path("", DashboardIndexView.as_view(), name="index"),
    path("gestor/<int:pk>/equipe/", GestorEquipeView.as_view(), name="gestor-equipe"),
    path("centro-custo/", CentroCustoDetalheView.as_view(), name="centro-custo"),
]