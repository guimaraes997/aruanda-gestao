from django.db import models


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
    fornecedor = models.ForeignKey(
        Fornecedor,
        on_delete=models.PROTECT,
        related_name="compras"
    )
    descricao = models.CharField(max_length=200)
    data_compra = models.DateField()
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.descricao} - {self.fornecedor.nome}"

    class Meta:
        ordering = ["-data_compra"]
        verbose_name = "Compra"
        verbose_name_plural = "Compras"