from rest_framework import viewsets
from rest_framework.exceptions import ValidationError

from .models import Curso
from .serializers import CursoSerializer


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer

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
    
