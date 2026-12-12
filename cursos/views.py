from django.db.models import Count, Q
from rest_framework import status, viewsets, filters
from django.db.models.deletion import ProtectedError
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from .models import Curso, Aluno, Aula, Matricula
from .serializers import (
    CursoSerializer,
    AlunoSerializer,
    AulaSerializer,
    MatriculaSerializer,
)

def obter_id_filtro(request, campo):
    valor = request.query_params.get(campo)

    if valor is None:
        return None

    try:
        valor = int(valor)

    except (ValueError, TypeError):
        raise ValidationError({
            campo: "Informe um ID inteiro válido."
        })

    if valor <= 0:
        raise ValidationError({
            campo: "O ID deve ser maior que zero."
        })

    return valor


class ModeloProtegidoViewSet(viewsets.ModelViewSet):
    """
    Um ModelViewSet que previne a deletação de objetos que são referênciados por outros modelos.
    """

    mensagem_exclusao_protegida = (
        "Não é possível excluir este registro, "
        "pois existem outros registros vinculados."
    )
    
    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(
                request, *args, **kwargs
            )
        except ProtectedError:
            return Response(
                {
                    "error": self.mensagem_exclusao_protegida
                },
                status=status.HTTP_409_CONFLICT,
            )


class CursoViewSet(ModeloProtegidoViewSet):
    mensagem_exclusao_protegida = (
        "Não é possível excluir este curso, pois existem aulas "
        "ou matrículas vinculadas a ele."
    )

    queryset = Curso.objects.prefetch_related("aulas", "alunos", "matriculas")
    serializer_class = CursoSerializer
    
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["titulo", "descricao", "instrutor"]
    ordering_fields = [
        "titulo",
        "nivel",
        "carga_horaria",
        "criado_em",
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
        
        aluno_id = obter_id_filtro(self.request, "aluno_id")
        if aluno_id is not None:
            queryset = queryset.filter(alunos__id=aluno_id)
        
        aula_id = obter_id_filtro(self.request, "aula_id")
        if aula_id is not None:
            queryset = queryset.filter(aulas__id=aula_id)
        
        return queryset.distinct()
    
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


class AlunoViewSet(ModeloProtegidoViewSet):
    mensagem_exclusao_protegida = (
        "Não é possível excluir este aluno, pois existem matrículas vinculadas a ele."
    )
    queryset = Aluno.objects.prefetch_related("cursos")
    serializer_class = AlunoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nome", "email", "cpf"]
    ordering_fields = ["nome", "data_cadastro"]
    ordering = ["nome"]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        if self.action != "list":
            return queryset
        
        curso_id = obter_id_filtro(self.request, "curso")
        if curso_id is not None:
            queryset = queryset.filter(curso__id=curso_id)
        
        return queryset.distinct()
        
        
class AulaViewSet(viewsets.ModelViewSet):
    queryset = Aula.objects.all()
    serializer_class = AulaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["titulo", "descricao"]
    ordering_fields = ["titulo", "ordem", "duracao_min"]
    ordering = ["curso", "ordem"]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        if self.action != "list":
            return queryset
        
        curso_id = obter_id_filtro(self.request, "curso")
        if curso_id is not None:
            queryset = queryset.filter(curso_id=curso_id)
        
        return queryset


class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["aluno__nome", "aluno__email", "curso__titulo"]
    ordering_fields = [
        "data_matricula",
        "progresso_percentual",
        "nota_final",
        "status",
    ]
    ordering = ["-data_matricula", "aluno_id"]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        if self.action != "list":
            return queryset
        
        aluno_id = obter_id_filtro(self.request, "aluno")
        if aluno_id is not None:
            queryset = queryset.filter(aluno_id=aluno_id)
        
        curso_id = obter_id_filtro(self.request, "curso")
        if curso_id is not None:
            queryset = queryset.filter(curso_id=curso_id)
        
        status_matricula = self.request.query_params.get("status")
        if status_matricula is not None:
            status_validos = [
                valor for valor, label in Matricula.STATUS_CHOICES
            ]
            if status_matricula not in status_validos:
                raise ValidationError({
                    "status": (
                        f"Status inválido. Escolha entre: "
                        f"{', '.join(status_validos)}."
                    )
                })
        
        queryset = queryset.filter(status=status_matricula)
        return queryset


@api_view(["GET"])
def cursos_resumo(request):
    cursos = Curso.objects.all()
    
    resumo = {
        "total_cursos": cursos.count(),
        "cursos_publicados": cursos.filter(publicado=True).count(),
        "cursos_nao_publicados": cursos.filter(publicado=False).count(),
        "cursos_por_nivel": {
            nivel.label: cursos.filter(nivel=nivel.value).count()
            for nivel in Curso.Nivel
        },
        "total_alunos": Aluno.objects.count(),
        "total_aulas": Aula.objects.count(),
        "total_matriculas": Matricula.objects.count(),
        "matriculas_ativas": Matricula.objects.filter(status="ativa").count(),
        "matriculas_concluidas": Matricula.objects.filter(status="concluida").count(),
        "matriculas_canceladas": Matricula.objects.filter(status="cancelada").count(),
        "matriculas_por_curso": list(
            cursos.annotate(total_matriculas=Count("matriculas")
            ).values(
                "titulo", "titulo", "total_matriculas")
        ),
    }
    return Response(resumo, status=status.HTTP_200_OK)


