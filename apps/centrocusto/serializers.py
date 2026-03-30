from rest_framework import serializers
from .models import CentroCusto


class CentroCustoSerializer(serializers.ModelSerializer):
    cliente_nome          = serializers.CharField(source="cliente.nome", read_only=True)
    total_alocacoes_ativas = serializers.IntegerField(read_only=True)

    class Meta:
        model  = CentroCusto
        fields = [
            "id", "codigo", "descricao", "cliente", "cliente_nome",
            "ativo", "total_alocacoes_ativas", "criado_em", "atualizado_em",
        ]
        read_only_fields = ["criado_em", "atualizado_em"]


class CentroCustoListSerializer(serializers.ModelSerializer):
    cliente_nome = serializers.CharField(source="cliente.nome", read_only=True)

    class Meta:
        model  = CentroCusto
        fields = ["id", "codigo", "descricao", "cliente_nome", "ativo"]