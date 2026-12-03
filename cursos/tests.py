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

    def test_carga_horaria_zero(self):
        self.dados["carga_horaria"] = 0

        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("carga_horaria", resposta.data)

    def test_carga_horaria_negativa(self):
        self.dados["carga_horaria"] = -10

        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("carga_horaria", resposta.data)

    def test_preco_negativo(self):
        self.dados["preco"] = "-50.00"

        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("preco", resposta.data)

    def test_cadastrar_curso_gratuito(self):
        self.dados["preco"] = "0.00"

        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )
        self.assertEqual(resposta.data["preco"], "0.00")

    def test_nivel_invalido(self):
        self.dados["nivel"] = "especialista"

        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("nivel", resposta.data)

    def test_titulo_obrigatorio(self):
        self.dados.pop("titulo")

        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("titulo", resposta.data)

    def test_instrutor_obrigatorio(self):
        self.dados.pop("instrutor")

        resposta = self.client.post(
            self.url, self.dados, format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("instrutor", resposta.data)

    def criar_curso_adicional(self):
        return Curso.objects.create(
            titulo="Desenvolvimento com React",
            descricao="Curso de desenvolvimento front-end.",
            instrutor="Carlos Silva",
            carga_horaria=60,
            preco="149.90",
            nivel="intermediario",
            publicado=True
        )

    def test_filtrar_por_nivel(self):
        self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"nivel": "iniciante"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(
            resposta.data[0]["nivel"], "iniciante"
        )

    def test_filtrar_cursos_publicados(self):
        curso = self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"publicado": "true"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["id"], curso.id)
        self.assertTrue(resposta.data[0]["publicado"])

    def test_filtrar_cursos_nao_publicados(self):
        self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"publicado": "false"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(resposta.data), 1)
        self.assertFalse(resposta.data[0]["publicado"])

    def test_combinar_filtros(self):
        curso = self.criar_curso_adicional()

        resposta = self.client.get(
            self.url,
            {
                "nivel": "intermediario",
                "publicado": "true"
            }
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["id"], curso.id)

    def test_buscar_por_titulo(self):
        curso = self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"search": "React"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["id"], curso.id)

    def test_buscar_por_instrutor(self):
        self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"search": "Maria Silva"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(
            resposta.data[0]["instrutor"], "Maria Silva"
        )

    def test_buscar_por_descricao(self):
        curso = self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"search": "front-end"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["id"], curso.id)

    def test_ordenacao_crescente(self):
        self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"ordering": "carga_horaria"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        cargas = [
            curso["carga_horaria"]
            for curso in resposta.data
        ]

        self.assertEqual(cargas, [40, 60])

    def test_ordenacao_decrescente(self):
        self.criar_curso_adicional()

        resposta = self.client.get(
            self.url, {"ordering": "-carga_horaria"}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        cargas = [
            curso["carga_horaria"]
            for curso in resposta.data
        ]

        self.assertEqual(cargas, [60, 40])

    def test_publicar_curso_valido(self):
        resposta = self.client.post(
            f"{self.url}{self.curso.id}/publicar/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.curso.refresh_from_db()
        self.assertTrue(self.curso.publicado)

    def test_publicar_curso_sem_descricao(self):
        self.curso.descricao = ""
        self.curso.save()

        resposta = self.client.post(
            f"{self.url}{self.curso.id}/publicar/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.curso.refresh_from_db()
        self.assertFalse(self.curso.publicado)

    def test_publicar_curso_com_descricao_em_branco(self):
        self.curso.descricao = "   "
        self.curso.save()

        resposta = self.client.post(
            f"{self.url}{self.curso.id}/publicar/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.curso.refresh_from_db()
        self.assertFalse(self.curso.publicado)

    def test_publicar_curso_com_carga_horaria_zero(self):
        Curso.objects.filter(id=self.curso.id).update(
            carga_horaria=0
        )

        resposta = self.client.post(
            f"{self.url}{self.curso.id}/publicar/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.curso.refresh_from_db()
        self.assertFalse(self.curso.publicado)

    def test_impedir_publicacao_direta(self):
        resposta = self.client.patch(
            f"{self.url}{self.curso.id}/",
            {"publicado": True},
            format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.curso.refresh_from_db()
        self.assertFalse(self.curso.publicado)

    def test_impedir_remocao_descricao_curso_publicado(self):
        curso = self.criar_curso_adicional()
        descricao_original = curso.descricao

        resposta = self.client.patch(
            f"{self.url}{curso.id}/",
            {"descricao": ""},
            format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn("descricao", resposta.data)

        curso.refresh_from_db()
        self.assertEqual(
            curso.descricao,
            descricao_original
        )

    def test_resumo_dos_cursos(self):
        self.criar_curso_adicional()

        resposta = self.client.get(
            f"{self.url}resumo/"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data["total"], 2)
        self.assertEqual(resposta.data["publicados"], 1)
        self.assertEqual(resposta.data["nao_publicados"], 1)
        self.assertIn("por_nivel", resposta.data)

        self.assertEqual(
            resposta.data["por_nivel"][Curso.Nivel.INICIANTE.label],
            1
        )

        self.assertEqual(
            resposta.data["por_nivel"][Curso.Nivel.INTERMEDIARIO.label],
            1
        )