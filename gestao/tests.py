
from datetime import date
from decimal import Decimal

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Fornecedor, Compra, Parcela
from .views import adicionar_meses


class TesteAdicaoMeses(TestCase):
    def test_adicionar_mes_com_dia_inexistente(self):
        resultado = adicionar_meses(date(2026, 1, 31), 1)
        self.assertEqual(resultado, date(2026, 2, 28))

    def test_adicionar_meses_entre_anos(self):
        resultado = adicionar_meses(date(2026, 12, 15), 1)
        self.assertEqual(resultado, date(2027, 1, 15))


class TesteGestao(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="teste",
            password="senha123"
        )
        self.fornecedor = Fornecedor.objects.create(
            nome="Fornecedor de Teste"
        )
        self.compra = Compra.objects.create(
            fornecedor=self.fornecedor,
            descricao="Compra de materiais",
            data_compra=date(2026, 12, 1),
            primeiro_vencimento=date(2027, 1, 10),
            valor_total=Decimal("100.00"),
            forma_pagamento=Compra.FormaPagamento.PARCELADO,
            quantidade_parcelas=3
        )

    def test_usuario_nao_autenticado_e_redirecionado(self):
        resposta = self.client.get(reverse("painel"))
        self.assertEqual(resposta.status_code, 302)

    def test_compra_e_criada_com_tres_parcelas(self):
        for numero, valor in [
            (1, Decimal("33.33")),
            (2, Decimal("33.33")),
            (3, Decimal("33.34")),
        ]:
            Parcela.objects.create(
                compra=self.compra,
                numero=numero,
                valor=valor,
                data_vencimento=date(2027, numero, 10)
            )

        self.assertEqual(self.compra.parcelas.count(), 3)

        soma = sum(
            parcela.valor for parcela in self.compra.parcelas.all()
        )
        self.assertEqual(soma, Decimal("100.00"))

    def test_marcar_parcela_como_paga(self):
        self.client.login(username="teste", password="senha123")

        parcela = Parcela.objects.create(
            compra=self.compra,
            numero=1,
            valor=Decimal("100.00"),
            data_vencimento=date(2027, 1, 10)
        )

        resposta = self.client.post(
            reverse("marcar_parcela_paga", args=[parcela.id])
        )

        parcela.refresh_from_db()

        self.assertEqual(parcela.status, Parcela.Status.PAGO)
        self.assertEqual(parcela.data_pagamento, date.today())
        self.assertEqual(resposta.status_code, 302)
