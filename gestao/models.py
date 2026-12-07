from django.db import models
from django.core.validators import MinValueValidator


class Fornecedor(models.Model):
    nome = models.CharField(max_length=150)
    telefone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ["nome"]
        verbose_name = "Fornecedor"
        verbose_name_plural = "Fornecedores"


class Compra(models.Model):
    class FormaPagamento(models.TextChoices):
        A_VISTA = "avista", "À vista"
        PARCELADO = "parcelado", "Parcelado"

    fornecedor = models.ForeignKey(
        Fornecedor,
        on_delete=models.PROTECT,
        related_name="compras"
    )
    descricao = models.CharField(max_length=200)
    data_compra = models.DateField()
    primeiro_vencimento = models.DateField(
    verbose_name="Data do primeiro vencimento"
)
    valor_total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    forma_pagamento = models.CharField(
        max_length=10,
        choices=FormaPagamento.choices,
        default=FormaPagamento.A_VISTA
    )
    quantidade_parcelas = models.PositiveIntegerField(default=1)
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.descricao} - {self.fornecedor.nome}"

    class Meta:
        ordering = ["-data_compra"]
        verbose_name = "Compra"
        verbose_name_plural = "Compras"


class Parcela(models.Model):
    class Status(models.TextChoices):
        PENDENTE = "pendente", "Pendente"
        PAGO = "pago", "Pago"
        VENCIDO = "vencido", "Vencido"

    compra = models.ForeignKey(
        Compra,
        on_delete=models.CASCADE,
        related_name="parcelas"
    )
    numero = models.PositiveIntegerField()
    valor = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    data_vencimento = models.DateField()
    data_pagamento = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDENTE
    )

    def __str__(self):
        return f"Parcela {self.numero} - {self.compra.descricao}"

    class Meta:
        ordering = ["data_vencimento"]
        verbose_name = "Parcela"
        verbose_name_plural = "Parcelas"
        unique_together = ("compra", "numero")