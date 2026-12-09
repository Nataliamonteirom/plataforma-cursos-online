from django.contrib import admin

from .models import Aluno, Aula, Curso, Matricula


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "titulo",
        "instrutor",
        "nivel",
        "carga_horaria",
        "preco",
        "publicado",
        "criado_em",
    )
    list_filter = ("nivel", "publicado", "criado_em")
    search_fields = ("titulo", "instrutor", "descricao")


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("nome", "email", "cpf", "ativo", "criado_em")
    list_filter = ("ativo", "criado_em")
    search_fields = ("nome", "email", "cpf")


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "curso", "ordem", "duracao_minutos", "publicada")
    list_filter = ("curso", "publicada")
    search_fields = ("titulo", "descricao", "curso__titulo")


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("aluno", "curso", "valor_pago", "ativa", "data_matricula")
    list_filter = ("ativa", "curso", "data_matricula")
    search_fields = ("aluno__nome", "aluno__email", "curso__titulo")