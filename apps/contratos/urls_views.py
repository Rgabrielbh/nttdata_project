from django.urls import path
from .views_frontend import (
    ContratoListView,ContratoDetailView, 
    ContratoCreateView, ContratoUpdateView, ContratoDeleteView,
    ContratoAnexoPCTCreateAjax,
    ContratoAnexoPCTDeleteAjax,
    ContratoAnexoPCTDeleteMultiploAjax,
)

urlpatterns = [
    path("", ContratoListView.as_view(), name="contratos-list"),
    path("novo/", ContratoCreateView.as_view(), name="contratos-create"),
    path("<int:pk>/", ContratoDetailView.as_view(), name="contratos-detail"),
    path("<int:pk>/editar/", ContratoUpdateView.as_view(), name="contratos-update"),
    path("<int:pk>/excluir/", ContratoDeleteView.as_view(), name="contratos-delete"),
    path("<int:pk>/pct/add/", ContratoAnexoPCTCreateAjax.as_view(),       name="contrato-pct-add"),
    path("<int:pk>/pct/<int:pct_pk>/delete/", ContratoAnexoPCTDeleteAjax.as_view(), name="contrato-pct-delete"),
    path("<int:pk>/pct/deletar-multiplos/", ContratoAnexoPCTDeleteMultiploAjax.as_view(), name="contrato-pct-delete-multiplo"),
]
