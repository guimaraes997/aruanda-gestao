from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Fornecedor, Compra
from .forms import FornecedorForm, CompraForm


@login_required
def lista_fornecedores(request):
    fornecedores = Fornecedor.objects.all()

    return render(
        request,
        "gestao/lista_fornecedores.html",
        {"fornecedores": fornecedores}
    )


@login_required
def cadastrar_fornecedor(request):
    if request.method == "POST":
        form = FornecedorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("lista_fornecedores")
    else:
        form = FornecedorForm()

    return render(
        request,
        "gestao/form_fornecedor.html",
        {"form": form}
    )


@login_required
def editar_fornecedor(request, id):
    fornecedor = get_object_or_404(Fornecedor, id=id)

    if request.method == "POST":
        form = FornecedorForm(request.POST, instance=fornecedor)

        if form.is_valid():
            form.save()
            return redirect("lista_fornecedores")
    else:
        form = FornecedorForm(instance=fornecedor)

    return render(
        request,
        "gestao/form_fornecedor.html",
        {"form": form}
    )


@login_required
def excluir_fornecedor(request, id):
    fornecedor = get_object_or_404(Fornecedor, id=id)

    if request.method == "POST":
        fornecedor.delete()
        return redirect("lista_fornecedores")

    return render(
        request,
        "gestao/confirmar_exclusao.html",
        {"fornecedor": fornecedor}
    )


@login_required
def lista_compras(request):
    compras = Compra.objects.select_related("fornecedor").all()

    return render(
        request,
        "gestao/lista_compras.html",
        {"compras": compras}
    )


@login_required
def cadastrar_compra(request):
    if request.method == "POST":
        form = CompraForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("lista_compras")
    else:
        form = CompraForm()

    return render(
        request,
        "gestao/form_compra.html",
        {"form": form}
    )