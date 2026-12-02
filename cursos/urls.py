from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r"cursos", views.CursoViewSet, basename="curso")

urlpatterns = [
    path("cursos/resumo/", views.cursos_resumo, name="cursos-resumo"),
    path("", include(router.urls)),
]
