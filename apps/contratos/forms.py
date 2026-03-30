from django import forms
from django.forms import inlineformset_factory
from .models import Contrato, ContratoAnexoPCT


class ContratoForm(forms.ModelForm):
    class Meta:
        model = Contrato
        fields = ["codigo", "descricao", "cliente", "fte", "dt_inicio", "dt_fim",
                  "renova", "ov_anterior", "resp_cliente", "contato_pre_vendas", "gerente_conta"]
        widgets = {
            "codigo": forms.TextInput(attrs={"class": "form-control"}),
            "descricao": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "cliente": forms.Select(attrs={"class": "form-select"}),
            "fte": forms.NumberInput(attrs={"class": "form-control", "step": "0.1"}),
            "dt_inicio": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "dt_fim": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "renova": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "ov_anterior": forms.TextInput(attrs={"class": "form-control"}),
            "resp_cliente": forms.TextInput(attrs={"class": "form-control"}),
            "contato_pre_vendas": forms.TextInput(attrs={"class": "form-control"}),
            "gerente_conta": forms.TextInput(attrs={"class": "form-control"}),
        }


ContratoAnexoPCTFormSet = inlineformset_factory(
    Contrato,
    ContratoAnexoPCT,
    fields=["nome", "arquivo"],
    extra=1,
    can_delete=True,
    widgets={
        "nome": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ex: PCT v1 — Jan/2025"}),
        "arquivo": forms.FileInput(attrs={"class": "form-control"}),
    }
)