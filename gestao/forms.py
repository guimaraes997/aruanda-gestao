from django import forms
from .models import Fornecedor, Compra


class FornecedorForm(forms.ModelForm):
    class Meta:
        model = Fornecedor
        fields = ["nome", "telefone", "email", "observacoes"]

        widgets = {
            "nome": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nome do fornecedor"
            }),
            "telefone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "(00) 00000-0000"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "email@exemplo.com"
            }),
            "observacoes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Observações sobre o fornecedor"
            }),
        }


class CompraForm(forms.ModelForm):
    class Meta:
        model = Compra
        fields = [
            "fornecedor",
            "descricao",
            "data_compra",
            "valor_total",
            "observacoes"
        ]

        widgets = {
            "fornecedor": forms.Select(attrs={
                "class": "form-select"
            }),
            "descricao": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Descrição dos materiais"
            }),
            "data_compra": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "valor_total": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "0,00",
                "step": "0.01",
                "min": "0.01"
            }),
            "observacoes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Observações sobre a compra"
            }),
        }