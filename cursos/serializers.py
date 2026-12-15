from rest_framework import serializers
from rest_framework.validators import UniqueValidator, UniqueTogetherValidator
from .models import Curso, Aluno, Aula, Matricula


class AlunoSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Aluno

        fields = [
            "id",
            "nome",
            "email",
            "cpf",
            "data_cadastro",
            "cursos",
        ]

        read_only_fields = [
            "id",
            "data_cadastro",
            "cursos",
        ]
        
        extra_kwargs = {
            "email": {
                "validators": [
                    UniqueValidator(
                        queryset=Aluno.objects.all(),
                        message="Este e-mail já está em uso.",
                    )
                ]
            },
            "cpf": {
                "validators": [
                    UniqueValidator(
                        queryset=Aluno.objects.all(),
                        message="Este CPF já está em uso.",
                    )
                ]
            },
        }

    def validate_cpf(self, value):
        if len(value) != 11 or not value.isascii() or not value.isdigit():
            raise serializers.ValidationError(
                "O CPF deve possuir exatamente 11 dígitos numéricos."
            )

        return value


class AulaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Aula

        fields = [
            "id",
            "titulo",
            "descricao",
            "duracao_min",
            "ordem",
            "video_url",
            "curso",
        ]

        read_only_fields = ["id"]
        
        extra_kwargs = {
            "curso": {
                "error_messages": {
                    "does_not_exist": "O curso especificado não existe.",
                    "incorrect_type": "ID de curso inválido.",
                    "required": "O curso é obrigatório.",
                }
            }
        }
        
        validators = [
            UniqueTogetherValidator(
                queryset=Aula.objects.all(),
                fields=["curso", "ordem"],
                message="Já existe uma aula com esta ordem neste curso.",
            )
        ]

    def validate_duracao_min(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "A duração da aula deve ser maior que zero."
            )

        return value

    def validate_ordem(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "A ordem da aula deve ser maior que zero."
            )

        return value


class MatriculaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Matricula

        fields = [
            "id",
            "aluno",
            "curso",
            "data_matricula",
            "status",
            "progresso_percentual",
            "nota_final",
        ]

        read_only_fields = [
            "id",
            "data_matricula",
        ]
        
        extra_kwargs = {
            "aluno": {
                "error_messages": {
                    "does_not_exist": "O aluno especificado não existe.",
                    "incorrect_type": "ID de aluno inválido.",
                    "required": "O aluno é obrigatório.",
                }
            },
            "curso": {
                "error_messages": {
                    "does_not_exist": "O curso especificado não existe.",
                    "incorrect_type": "ID de curso inválido.",
                    "required": "O curso é obrigatório.",
                }
            },
        }

        validators = [
            UniqueTogetherValidator(
                queryset=Matricula.objects.all(),
                fields=["aluno", "curso"],
                message="O aluno já possui uma matrícula neste curso.",
            )
        ]

    def validate_progresso_percentual(self, value):
        if not 0 <= value <= 100:
            raise serializers.ValidationError(
                "O progresso deve estar entre 0 e 100."
            )

        return value

    def validate_nota_final(self, value):
        if value is not None and not 0 <= value <= 10:
            raise serializers.ValidationError(
                "A nota final deve estar entre 0 e 10."
            )

        return value

    def validate_curso(self, value):
        if self.instance is None or self.instance.curso_id != value.id:
            if not value.publicado:
                raise serializers.ValidationError(
                    "Não é possível realizar uma matrícula em um curso não publicado."
            )

        return value


class CursoSerializer(serializers.ModelSerializer):
    aulas = AulaSerializer(many=True, read_only=True)

    class Meta:
        model = Curso
        fields = [
            "id",
            "titulo",
            "descricao",
            "instrutor",
            "carga_horaria",
            "nivel",
            "preco",
            "publicado",
            "criado_em",
            "aulas",
            "alunos",
            "matriculas",
        ]
        
        read_only_fields = [
            "id",
            "publicado",
            "criado_em",
            "aulas",
            "alunos",
            "matriculas",
        ]
        
        extra_kwargs = {
            "carga_horaria": {
                "error_messages": {
                    "min_value": "A carga horária deve ser maior que zero."
                }
            },
            "preco": {
                "error_messages": {
                    "min_value": "O preço não pode ser negativo."
                }
            },
        }

    def validate_carga_horaria(self, value):
        if value <= 0:
            raise serializers.ValidationError("A carga horária deve ser maior que zero.")
        return value

    def validate_preco(self, value):
        if value < 0:
            raise serializers.ValidationError("O preço não pode ser negativo.")
        return value

    def validate_descricao(self, value):
        if self.instance is not None:
            if self.instance.publicado and not value.strip():
                raise serializers.ValidationError(
                    "Não é possível remover a descrição de um curso publicado."
                )

        return value
