
from django.urls import path
from . import views

urlpatterns = [
    path("", views.painel, name="painel"),

    path("fornecedores/", views.lista_fornecedores, name="lista_fornecedores"),
    path("fornecedores/novo/", views.cadastrar_fornecedor, name="cadastrar_fornecedor"),
    path("fornecedores/editar/<int:id>/", views.editar_fornecedor, name="editar_fornecedor"),
    path("fornecedores/excluir/<int:id>/", views.excluir_fornecedor, name="excluir_fornecedor"),

    path("compras/", views.lista_compras, name="lista_compras"),
    path("compras/nova/", views.cadastrar_compra, name="cadastrar_compra"),
    path("compras/<int:compra_id>/parcelas/", views.lista_parcelas, name="lista_parcelas"),

    path(
        "parcelas/<int:parcela_id>/pagar/",
        views.marcar_parcela_paga,
        name="marcar_parcela_paga"
    ),
]
