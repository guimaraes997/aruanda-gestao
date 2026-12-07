from django.urls import path
from . import views

urlpatterns = [
    # Fornecedores
    path("", views.lista_fornecedores, name="lista_fornecedores"),
    path("fornecedores/novo/", views.cadastrar_fornecedor, name="cadastrar_fornecedor"),
    path("fornecedores/editar/<int:id>/", views.editar_fornecedor, name="editar_fornecedor"),
    path("fornecedores/excluir/<int:id>/", views.excluir_fornecedor, name="excluir_fornecedor"),

    # Compras
    path("compras/", views.lista_compras, name="lista_compras"),
    path("compras/nova/", views.cadastrar_compra, name="cadastrar_compra"),
]