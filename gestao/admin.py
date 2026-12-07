from django.contrib import admin
from .models import Fornecedor, Compra, Parcela


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ("nome", "telefone", "email")
    search_fields = ("nome", "telefone", "email")


@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):
    list_display = (
        "descricao",
        "fornecedor",
        "data_compra",
        "valor_total",
        "forma_pagamento",
        "quantidade_parcelas",
    )
    search_fields = ("descricao", "fornecedor__nome")
    list_filter = ("data_compra", "fornecedor", "forma_pagamento")


@admin.register(Parcela)
class ParcelaAdmin(admin.ModelAdmin):
    list_display = (
        "compra",
        "numero",
        "valor",
        "data_vencimento",
        "data_pagamento",
        "status",
    )
    search_fields = ("compra__descricao", "compra__fornecedor__nome")
    list_filter = ("status", "data_vencimento")