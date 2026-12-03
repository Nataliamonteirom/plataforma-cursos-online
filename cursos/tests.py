from rest_framework.test import APITestCase
from rest_framework import status
from cursos.models import Curso


class CursoAPITestCase(APITestCase):

    def setUp(self):
        self.url = "/api/cursos/"

        self.curso = Curso.objects.create(
            titulo="Python do Zero",
            descricao="Curso introdutorio de Python.",
            instrutor="Maria Silva",
            carga_horaria=40,
            preco="99.90",
            nivel="iniciante",
            publicado=False
        )

        self.dados = {
            "titulo": "Introducao ao Django",
            "descricao": "Curso de desenvolvimento back-end.",
            "instrutor": "Carlos Silva",
            "carga_horaria": 60,
            "preco": "149.90",
            "nivel": "intermediario"
        }

    def test_listar_cursos(self):
        resposta = self.client.get(self.url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

    def test_cadastrar_curso(self):
        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(Curso.objects.count(), 2)
        self.assertEqual(
            resposta.data["titulo"],
            self.dados["titulo"]
        )
        self.assertFalse(resposta.data["publicado"])

    def test_consultar_curso(self):
        resposta = self.client.get(
            f"{self.url}{self.curso.id}/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(
            resposta.data["titulo"],
            self.curso.titulo
        )

    def test_atualizar_curso_put(self):
        resposta = self.client.put(
            f"{self.url}{self.curso.id}/",
            self.dados,
            format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.curso.refresh_from_db()

        self.assertEqual(
            self.curso.titulo,
            self.dados["titulo"]
        )

    def test_atualizar_curso_patch(self):
        resposta = self.client.patch(
            f"{self.url}{self.curso.id}/",
            {"carga_horaria": 80},
            format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.curso.refresh_from_db()

        self.assertEqual(self.curso.carga_horaria, 80)

    def test_excluir_curso(self):
        resposta = self.client.delete(
            f"{self.url}{self.curso.id}/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Curso.objects.filter(id=self.curso.id).exists()
        )

    def test_consultar_curso_inexistente(self):
        resposta = self.client.get(
            f"{self.url}99999/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_404_NOT_FOUND
        )