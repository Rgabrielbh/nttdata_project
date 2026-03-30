from django.urls import path
from .views_frontend import (
    CentroCustoListView, CentroCustoDetailView,
    CentroCustoCreateView, CentroCustoUpdateView, CentroCustoDeleteView,
)

urlpatterns = [
    path("", CentroCustoListView.as_view(),   name="centrocusto-list"),
    path("novo/", CentroCustoCreateView.as_view(), name="centrocusto-create"),
    path("<int:pk>/", CentroCustoDetailView.as_view(), name="centrocusto-detail"),
    path("<int:pk>/editar/", CentroCustoUpdateView.as_view(), name="centrocusto-update"),
    path("<int:pk>/excluir/", CentroCustoDeleteView.as_view(), name="centrocusto-delete"),
]