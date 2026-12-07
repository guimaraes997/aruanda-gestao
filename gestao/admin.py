from django.contrib import admin
from .models import Fornecedor, Compra


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ("nome", "telefone", "email")
    search_fields = ("nome", "telefone", "email")


@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):
    list_display = ("descricao", "fornecedor", "data_compra", "valor_total")
    search_fields = ("descricao", "fornecedor__nome")
    list_filter = ("data_compra", "fornecedor")