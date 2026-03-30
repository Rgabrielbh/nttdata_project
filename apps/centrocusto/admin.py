from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import CentroCusto


@admin.register(CentroCusto)
class CentroCustoAdmin(admin.ModelAdmin):
    list_display  = ("codigo", "descricao", "cliente", "ativo", "total_alocacoes_ativas")
    list_filter   = ("ativo", "cliente")
    search_fields = ("codigo", "descricao", "cliente__nome")
    ordering      = ("codigo",)
    readonly_fields = ("criado_em", "atualizado_em")

    fieldsets = (
        (None, {
            "fields": ("codigo", "descricao", "cliente", "ativo")
        }),
        (_("Datas"), {
            "fields": ("criado_em", "atualizado_em"),
            "classes": ("collapse",),
        }),
    )

    @admin.display(description=_("Alocações ativas"))
    def total_alocacoes_ativas(self, obj):
        return obj.total_alocacoes_ativas