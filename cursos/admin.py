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
    list_display = ("nome", "email", "cpf", "data_cadastro")
    list_filter = ("data_cadastro",)
    search_fields = ("nome", "email", "cpf")


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "curso", "ordem", "duracao_min", "video_url")
    list_filter = ("curso",)
    search_fields = ("titulo", "descricao", "curso__titulo")


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = (
        "aluno",
        "curso",
        "status",
        "progresso_percentual",
        "nota_final",
        "data_matricula",
    )
    list_filter = ("status", "curso", "data_matricula")
    search_fields = ("aluno__nome", "aluno__email", "curso__titulo")