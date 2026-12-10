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
    cpf = models.CharField(max_length=11, unique=True)
    data_cadastro = models.DateField(auto_now_add=True)
    cursos = models.ManyToManyField(
        Curso,
        through="Matricula",
        related_name="alunos",
    )

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return f"{self.nome} ({self.cpf})"


class Aula(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    duracao_min = models.PositiveIntegerField()
    ordem = models.PositiveIntegerField()
    video_url = models.URLField()
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name="aulas",
    )

    class Meta:
        ordering = ["curso", "ordem"]
        constraints = [
            models.UniqueConstraint(
                fields=["curso", "ordem"],
                name="unique_aula_curso_ordem",
            )
        ]

    def __str__(self):
        return f"{self.curso.titulo} - {self.ordem}. {self.titulo}"


class Matricula(models.Model):
    STATUS_CHOICES = [
        ("ativa", "Ativa"),
        ("concluida", "Concluída"),
        ("cancelada", "Cancelada"),
    ]

    data_matricula = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ativa",
    )
    progresso_percentual = models.PositiveIntegerField(default=0)
    nota_final = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        null=True,
        blank=True,
    )
    aluno = models.ForeignKey(
        Aluno,
        on_delete=models.PROTECT,
        related_name="matriculas",
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.PROTECT,
        related_name="matriculas",
    )

    class Meta:
        ordering = ["-data_matricula", "aluno"]
        constraints = [
            models.UniqueConstraint(
                fields=["aluno", "curso"],
                name="unique_matricula_aluno_curso",
            )
        ]

    def __str__(self):
        return f"{self.aluno.nome} -> {self.curso.titulo} ({self.status})"