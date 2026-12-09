from django.db import models
from django.core.validators import MinValueValidator
from django.db import models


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
        validators=[MinValueValidator(0)],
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

    def _str_(self):
        return self.titulo


class Aluno(models.Model):
    nome = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    cpf = models.CharField(max_length=14, unique=True)
    data_nascimento = models.DateField(null=True, blank=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]

    def _str_(self):
        return f"{self.nome} ({self.email})"


class Aula(models.Model):
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name="aulas",
    )
    titulo = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    duracao_minutos = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    publicada = models.BooleanField(default=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["curso", "ordem"]
        constraints = [
            models.UniqueConstraint(
                fields=["curso", "ordem"],
                name="unique_ordem_por_curso",
            )
        ]

    def _str_(self):
        return f"{self.curso.titulo} - Aula {self.ordem}: {self.titulo}"


class Matricula(models.Model):
    aluno = models.ForeignKey(
        Aluno,
        on_delete=models.CASCADE,
        related_name="matriculas",
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.PROTECT,
        related_name="matriculas",
    )
    valor_pago = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    ativa = models.BooleanField(default=True)
    data_matricula = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-data_matricula", "aluno"]
        constraints = [
            models.UniqueConstraint(
                fields=["aluno", "curso"],
                name="unique_matricula_aluno_curso",
            )
        ]

    def _str_(self):
        return f"{self.aluno.nome} -> {self.curso.titulo}"