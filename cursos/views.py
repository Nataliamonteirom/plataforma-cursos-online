from rest_framework import status, viewsets, filters
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from .models import Curso
from .serializers import CursoSerializer


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
    
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["titulo", "descricao", "instrutor"]
    ordering_fields = [
        "titulo",
        "nivel",
        "carga_horaria",
        "criado_em",
        "nivel",
    ]
    ordering = ["-criado_em", "titulo"]
    

    def get_queryset(self):
        queryset = super().get_queryset()
        
        if self.action != "list":
            return queryset
        
        nivel = self.request.query_params.get("nivel")
        if nivel is not None:
            if nivel not in Curso.Nivel.values:
                raise ValidationError(
                    {"nivel": f"Nível inválido. Escolha entre: {', '.join(Curso.Nivel.values)}."}
                )
            queryset = queryset.filter(nivel=nivel)

        publicado = self.request.query_params.get("publicado")
        if publicado is not None:
            publicado = publicado.lower()
            if publicado == "true":
                queryset = queryset.filter(publicado=True)
            elif publicado == "false":
                queryset = queryset.filter(publicado=False)
            else:
                raise ValidationError(
                    {"publicado": "Valor inválido. Use 'true' ou 'false'."}
                )
        return queryset
    
    @action(detail=True, methods=["post"])
    def publicar(self, request, pk=None):
        curso = self.get_object()
        if not curso.descricao.strip():
            return Response(
                {"error": "Não é possível publicar um curso sem descrição."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        
        if curso.carga_horaria <= 0:
            return Response(
                {"error": "O curso precisa possuir uma carga horária maior que zero."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        
        curso.publicado = True
        curso.save(update_fields=["publicado"])
        serializer = self.get_serializer(curso)
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def cursos_resumo(request):
    cursos = Curso.objects.all()
    
    resumo = {
        "total": cursos.count(),
        "publicados": cursos.filter(publicado=True).count(),
        "nao_publicados": cursos.filter(publicado=False).count(),
        "por_nivel": {
            nivel.label: cursos.filter(nivel=nivel.value).count()
            for nivel in Curso.Nivel
        },
    }
    return Response(resumo, status=status.HTTP_200_OK)
