from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from apps.colaboradores.views_frontend import GestorRequired
from apps.projetos.models import ColaboradorProjeto
from .models import CentroCusto
from .forms import CentroCustoForm


class CentroCustoListView(LoginRequiredMixin, ListView):
    model = CentroCusto
    template_name = "centrocusto/list.html"
    context_object_name = "centros"
    paginate_by = 20

    def get_queryset(self):
        qs = CentroCusto.objects.select_related("cliente")
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(codigo__icontains=q) | qs.filter(descricao__icontains=q)
        return qs


class CentroCustoDetailView(LoginRequiredMixin, DetailView):
    model = CentroCusto
    template_name = "centrocusto/detail.html"
    context_object_name = "cc"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["alocacoes"] = (
            ColaboradorProjeto.objects
            .filter(dt_fim__isnull=True, centro_custo=self.object)
            .select_related("id_colaborador", "id_proj", "id_cliente")
            .order_by("id_colaborador__nome")
        )
        ctx["historico"] = (
            ColaboradorProjeto.objects
            .filter(dt_fim__isnull=False, centro_custo=self.object)
            .select_related("id_colaborador", "id_proj", "id_cliente")
            .order_by("-dt_fim")[:20]
        )
        return ctx


class CentroCustoCreateView(LoginRequiredMixin, GestorRequired, CreateView):
    model = CentroCusto
    form_class = CentroCustoForm
    template_name = "centrocusto/form.html"
    success_url = reverse_lazy("centrocusto-list")
    extra_context = {"titulo": _("Novo Centro de Custo"), "action": _("Cadastrar")}

    def form_valid(self, form):
        messages.success(self.request, _("Centro de custo cadastrado."))
        return super().form_valid(form)


class CentroCustoUpdateView(LoginRequiredMixin, GestorRequired, UpdateView):
    model = CentroCusto
    form_class = CentroCustoForm
    template_name = "centrocusto/form.html"
    extra_context = {"titulo": _("Editar Centro de Custo"), "action": _("Salvar")}

    def get_success_url(self):
        return reverse_lazy("centrocusto-detail", kwargs={"pk": self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, _("Centro de custo atualizado."))
        return super().form_valid(form)


class CentroCustoDeleteView(LoginRequiredMixin, GestorRequired, DeleteView):
    model = CentroCusto
    template_name = "centrocusto/confirm_delete.html"
    success_url = reverse_lazy("centrocusto-list")
    context_object_name = "cc"

    def form_valid(self, form):
        messages.success(self.request, _("Centro de custo removido."))
        return super().form_valid(form)