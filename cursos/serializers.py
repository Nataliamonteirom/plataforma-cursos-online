from rest_framework import serializers
from .models import Curso


class CursoSerializer(serializers.ModelSerializer):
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
            "criado_em"
        ]
        read_only_fields = ["id", "publicado", "criado_em"]
    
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
