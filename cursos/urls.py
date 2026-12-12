from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r"cursos", views.CursoViewSet, basename="curso")
router.register(r"alunos", views.AlunoViewSet, basename="aluno")
router.register(r"aulas", views.AulaViewSet, basename="aula")
router.register(r"matriculas", views.MatriculaViewSet, basename="matricula")

urlpatterns = [
    path("cursos/resumo/", views.cursos_resumo, name="cursos-resumo"),
    path("", include(router.urls)),
]
