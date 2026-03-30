from django import forms
from .models import Projeto, GestorProjeto, ColaboradorProjeto
from apps.colaboradores.models import Colaborador
from apps.centrocusto.models import CentroCusto

class ProjetoForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["centro_custo"].queryset = (
            CentroCusto.objects.filter(ativo=True).order_by("codigo")
        )
        self.fields["centro_custo"].required = False
        self.fields["centro_custo"].empty_label = "— Sem centro de custo —"
        self.fields["centro_custo"].widget.attrs.update({"class": "form-select"})

    class Meta:
        model = Projeto
        fields = [
            "nome_proj_ntt", "descricao", "id_cliente", "contrato",
            "qte_pessoas", "qte_pessoas_atual", "contrato_pend", "ov",
            "dt_inicio", "dt_fim", "url", "gestor", "centro_custo", "ativo",
        ]
        
        widgets = {
            "nome_proj_ntt": forms.TextInput(attrs={"class":"form-control"}),
            "descricao": forms.Textarea(attrs={"class":"form-control","rows":3}),
            "id_cliente": forms.Select(attrs={"class":"form-select"}),
            "contrato": forms.Select(attrs={"class":"form-select"}),
            "qte_pessoas": forms.NumberInput(attrs={"class":"form-control"}),
            "qte_pessoas_atual": forms.NumberInput(attrs={"class":"form-control"}),
            "contrato_pend": forms.CheckboxInput(attrs={"class":"form-check-input"}),
            "ov": forms.TextInput(attrs={"class":"form-control"}),
            "dt_inicio": forms.DateInput(attrs={"class":"form-control","type":"date"}),
            "dt_fim": forms.DateInput(attrs={"class":"form-control","type":"date"}),
            "url": forms.URLInput(attrs={"class":"form-control","placeholder":"https://"}),
            "gestor": forms.Select(attrs={"class":"form-select"}),
            "ativo": forms.CheckboxInput(attrs={"class":"form-check-input"}),
        }

class ColaboradorProjetoForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["centro_custo"].queryset = (
            CentroCusto.objects.filter(ativo=True).order_by("codigo")
        )
        self.fields["centro_custo"].required = False
        self.fields["centro_custo"].empty_label = "— Sem centro de custo —"
        self.fields["centro_custo"].widget.attrs.update({"class": "form-select"})

    class Meta:
        model = ColaboradorProjeto
        fields = [
            "id_colaborador", "id_cliente", "funcao", "squad",
            "centro_custo", "dt_inicio", "dt_fim", "p01", "p02", "gestor",
        ]
        widgets = {
            "id_colaborador": forms.Select(attrs={"class": "form-select"}),
            "id_cliente":     forms.Select(attrs={"class": "form-select"}),
            "funcao":         forms.TextInput(attrs={"class": "form-control"}),
            "squad":          forms.TextInput(attrs={"class": "form-control"}),
            "dt_inicio":      forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "dt_fim":         forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "p01":            forms.Select(attrs={"class": "form-select"}),
            "p02":            forms.Select(attrs={"class": "form-select"}),
            "gestor":         forms.Select(attrs={"class": "form-select"}),
        }
