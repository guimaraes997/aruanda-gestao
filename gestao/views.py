
import calendar
from datetime import date
from decimal import Decimal, ROUND_DOWN

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Sum
from django.views.decorators.http import require_POST

from .models import Fornecedor, Compra, Parcela
from .forms import FornecedorForm, CompraForm


def adicionar_meses(data, meses):
    mes_total = data.month - 1 + meses
    ano = data.year + mes_total // 12
    mes = mes_total % 12 + 1

    dia = min(data.day, calendar.monthrange(ano, mes)[1])

    return date(ano, mes, dia)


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
            with transaction.atomic():
                compra = form.save()

                if compra.forma_pagamento == Compra.FormaPagamento.A_VISTA:
                    quantidade = 1
                else:
                    quantidade = compra.quantidade_parcelas

                valor_base = (
                    compra.valor_total / quantidade
                ).quantize(
                    Decimal("0.01"),
                    rounding=ROUND_DOWN
                )

                for numero in range(1, quantidade + 1):
                    if numero == quantidade:
                        valor_parcela = (
                            compra.valor_total
                            - valor_base * (quantidade - 1)
                        )
                    else:
                        valor_parcela = valor_base

                    vencimento = adicionar_meses(
                        compra.primeiro_vencimento,
                        numero - 1
                    )

                    Parcela.objects.create(
                        compra=compra,
                        numero=numero,
                        valor=valor_parcela,
                        data_vencimento=vencimento,
                        status=Parcela.Status.PENDENTE
                    )

            return redirect("lista_compras")
    else:
        form = CompraForm()

    return render(
        request,
        "gestao/form_compra.html",
        {"form": form}
    )


@login_required
def lista_parcelas(request, compra_id):
    compra = get_object_or_404(Compra, id=compra_id)

    hoje = date.today()

    compra.parcelas.filter(
        status=Parcela.Status.PENDENTE,
        data_vencimento__lt=hoje
    ).update(status=Parcela.Status.VENCIDO)

    parcelas = compra.parcelas.all()

    return render(
        request,
        "gestao/lista_parcelas.html",
        {
            "compra": compra,
            "parcelas": parcelas
        }
    )


@login_required
@require_POST
def marcar_parcela_paga(request, parcela_id):
    parcela = get_object_or_404(Parcela, id=parcela_id)

    if parcela.status != Parcela.Status.PAGO:
        parcela.status = Parcela.Status.PAGO
        parcela.data_pagamento = date.today()
        parcela.save(update_fields=["status", "data_pagamento"])

    return redirect("lista_parcelas", compra_id=parcela.compra_id)

@login_required
def painel(request):
    hoje = date.today()

    # Atualiza parcelas pendentes que já venceram
    Parcela.objects.filter(
        status=Parcela.Status.PENDENTE,
        data_vencimento__lt=hoje
    ).update(status=Parcela.Status.VENCIDO)

    total_compras = Compra.objects.count()

    valor_compras = Compra.objects.aggregate(
        total=Sum("valor_total")
    )["total"] or Decimal("0.00")

    valor_pago = Parcela.objects.filter(
        status=Parcela.Status.PAGO
    ).aggregate(total=Sum("valor"))["total"] or Decimal("0.00")

    valor_pendente = Parcela.objects.filter(
        status=Parcela.Status.PENDENTE
    ).aggregate(total=Sum("valor"))["total"] or Decimal("0.00")

    valor_vencido = Parcela.objects.filter(
        status=Parcela.Status.VENCIDO
    ).aggregate(total=Sum("valor"))["total"] or Decimal("0.00")

    proximas_parcelas = Parcela.objects.filter(
        status=Parcela.Status.PENDENTE
    ).select_related(
        "compra", "compra__fornecedor"
    ).order_by("data_vencimento")[:5]

    return render(
        request,
        "gestao/painel.html",
        {
            "total_compras": total_compras,
            "valor_compras": valor_compras,
            "valor_pago": valor_pago,
            "valor_pendente": valor_pendente,
            "valor_vencido": valor_vencido,
            "proximas_parcelas": proximas_parcelas,
        }
    )
