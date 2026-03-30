from django import forms
from .models import CentroCusto


class CentroCustoForm(forms.ModelForm):
    class Meta:
        model = CentroCusto
        fields = ["codigo", "descricao", "cliente", "ativo"]
        widgets = {
            "codigo":    forms.TextInput(attrs={"class": "form-control"}),
            "descricao": forms.TextInput(attrs={"class": "form-control"}),
            "cliente":   forms.Select(attrs={"class": "form-select"}),
            "ativo":     forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }