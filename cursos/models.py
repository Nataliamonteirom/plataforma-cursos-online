from django.db import models
from django.core.validators import MinValueValidator


class Curso(models.Model):
    class Nivel(models.TextChoices):
        INICIANTE = "iniciante", "Iniciante"
        INTERMEDIARIO = "intermediario", "Intermediario"
        AVANCADO = "avancado", "Avancado"

    titulo = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)
    instrutor = models.CharField(max_length=120)
    carga_horaria = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    preco = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    nivel = models.CharField(
        max_length=20,
        choices=Nivel.choices,
        default=Nivel.INICIANTE,
    )
    publicado = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em", "titulo"]

    def __str__(self):
        return self.titulo