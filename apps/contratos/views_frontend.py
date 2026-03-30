from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from apps.colaboradores.views_frontend import GestorRequired
from django.shortcuts import redirect
from .models import Contrato, ContratoAnexoPCT
from .forms import ContratoForm, ContratoAnexoPCTFormSet
from django.utils import timezone
from datetime import timedelta

import json
from django.http import JsonResponse
from django.views import View


class ContratoListView(LoginRequiredMixin, ListView):
    model = Contrato
    template_name = "contratos/list.html"
    context_object_name = "contratos"
    paginate_by = 20

    def get_queryset(self):
        qs = Contrato.objects.select_related("cliente").order_by("-dt_inicio")

        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(codigo__icontains=q) | qs.filter(cliente__nome__icontains=q)

        ativo = self.request.GET.get("ativo")
        if ativo == "1":
            qs = qs.filter(dt_fim__gte=timezone.now().date())
        elif ativo == "0":
            qs = qs.filter(dt_fim__lt=timezone.now().date())

        # Filtro dinâmico do dashboard — contratos vencendo em X dias
        vencimento = self.request.GET.get("vencimento")
        if vencimento:
            try:
                dias = int(vencimento)
                hoje = timezone.now().date()
                qs = qs.filter(dt_fim__gte=hoje, dt_fim__lte=hoje + timedelta(days=dias))
            except (ValueError, TypeError):
                pass

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # Repassa o filtro para o template poder exibir badge/aviso
        vencimento = self.request.GET.get("vencimento")
        if vencimento:
            ctx["filtro_vencimento"] = vencimento
        return ctx


class ContratoDetailView(LoginRequiredMixin, DetailView):
    model = Contrato
    template_name = "contratos/detail.html"
    context_object_name = "contrato"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["projetos"] = self.object.projetos.filter(ativo=True)
        return ctx


class ContratoCreateView(LoginRequiredMixin, GestorRequired, CreateView):
    model = Contrato
    form_class = ContratoForm
    template_name = "contratos/form.html"
    success_url = reverse_lazy("contratos-list")
    extra_context = {"titulo": _("Novo Contrato"), "action": _("Cadastrar")}

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["pct_formset"] = ContratoAnexoPCTFormSet(
            self.request.POST or None,
            self.request.FILES or None
        )
        return ctx

    def form_valid(self, form):
        ctx = self.get_context_data()
        pct_formset = ctx["pct_formset"]
        if pct_formset.is_valid():
            self.object = form.save()
            pct_formset.instance = self.object
            pct_formset.save()
            messages.success(self.request, _("Contrato cadastrado."))
            return redirect(self.success_url)
        return self.render_to_response(self.get_context_data(form=form))


class ContratoUpdateView(LoginRequiredMixin, GestorRequired, UpdateView):
    model = Contrato
    form_class = ContratoForm
    template_name = "contratos/form.html"
    extra_context = {"titulo": _("Editar Contrato"), "action": _("Salvar")}

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["pct_formset"] = ContratoAnexoPCTFormSet(
            self.request.POST or None,
            self.request.FILES or None,
            instance=self.object
        )
        return ctx

    def form_valid(self, form):
        ctx = self.get_context_data()
        pct_formset = ctx["pct_formset"]
        if pct_formset.is_valid():
            self.object = form.save()
            pct_formset.instance = self.object
            pct_formset.save()
            messages.success(self.request, _("Contrato atualizado."))
            return redirect(self.get_success_url())
        return self.render_to_response(self.get_context_data(form=form))

    def get_success_url(self):
        return reverse_lazy("contratos-detail", kwargs={"pk": self.object.pk})


class ContratoDeleteView(LoginRequiredMixin, GestorRequired, DeleteView):
    model = Contrato
    template_name = "contratos/confirm_delete.html"
    success_url = reverse_lazy("contratos-list")
    context_object_name = "contrato"

    def form_valid(self, form):
        messages.success(self.request, _("Contrato removido."))
        return super().form_valid(form)


class ContratoAnexoPCTCreateAjax(LoginRequiredMixin, GestorRequired, View):
    def post(self, request, pk):
        from django.shortcuts import get_object_or_404
        contrato = get_object_or_404(Contrato, pk=pk)
        nome     = request.POST.get("nome", "").strip()
        arquivo  = request.FILES.get("arquivo")
        pct_id   = request.POST.get("pct_id")

        if pct_id:
            pct = get_object_or_404(ContratoAnexoPCT, pk=pct_id, contrato=contrato)
            pct.nome = nome
            if arquivo:
                pct.arquivo.delete(save=False)
                pct.arquivo = arquivo
            pct.save()
        else:
            if not arquivo:
                return JsonResponse({"ok": False, "error": "Arquivo obrigatório."}, status=400)
            pct = ContratoAnexoPCT.objects.create(contrato=contrato, nome=nome, arquivo=arquivo)

        return JsonResponse({
            "ok":   True,
            "id":   pct.pk,
            "nome": pct.nome or "PCT",
            "url":  pct.arquivo.url,
            "data": pct.enviado_em.strftime("%d/%m/%Y"),
        })


class ContratoAnexoPCTDeleteAjax(LoginRequiredMixin, GestorRequired, View):
    def post(self, request, pk, pct_pk):
        from django.shortcuts import get_object_or_404
        pct = get_object_or_404(ContratoAnexoPCT, pk=pct_pk, contrato_id=pk)
        pct.arquivo.delete(save=False)
        pct.delete()
        return JsonResponse({"ok": True})


class ContratoAnexoPCTDeleteMultiploAjax(LoginRequiredMixin, GestorRequired, View):
    def post(self, request, pk):
        ids  = request.POST.getlist("ids[]")
        pcts = ContratoAnexoPCT.objects.filter(contrato_id=pk, pk__in=ids)
        for pct in pcts:
            pct.arquivo.delete(save=False)
        pcts.delete()
        return JsonResponse({"ok": True})