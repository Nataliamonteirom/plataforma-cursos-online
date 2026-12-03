from django.contrib import admin
from .models import Curso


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