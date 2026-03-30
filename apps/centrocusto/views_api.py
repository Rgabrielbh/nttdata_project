from rest_framework import viewsets, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .models import CentroCusto
from .serializers import CentroCustoSerializer, CentroCustoListSerializer


class CentroCustoViewSet(viewsets.ModelViewSet):
    queryset = CentroCusto.objects.select_related("cliente").order_by("codigo")
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields  = ["codigo", "descricao", "cliente__nome"]
    filterset_fields = ["ativo", "cliente"]
    ordering_fields  = ["codigo", "descricao"]

    def get_serializer_class(self):
        if self.action == "list":
            return CentroCustoListSerializer
        return CentroCustoSerializer