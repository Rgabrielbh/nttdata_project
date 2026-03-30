from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.clientes.models import Cliente


class CentroCusto(models.Model):
    codigo = models.CharField(_("código"), max_length=50, unique=True)
    descricao = models.CharField(_("descrição"), max_length=255, blank=True)
    cliente = models.ForeignKey(
        Cliente, on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="centros_custo",
        verbose_name=_("cliente")
    )
    ativo = models.BooleanField(_("ativo"), default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("centro de custo")
        verbose_name_plural = _("centros de custo")
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo} — {self.descricao}"

    @property
    def total_alocacoes_ativas(self):
        from apps.projetos.models import ColaboradorProjeto
        return ColaboradorProjeto.objects.filter(
            centro_custo=self, dt_fim__isnull=True
        ).count()