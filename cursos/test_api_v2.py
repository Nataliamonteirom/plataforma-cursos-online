from rest_framework import status
from rest_framework.test import APITestCase

from .models import Aluno, Aula, Curso, Matricula


class SegundaEntregaAPITestCase(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.curso = Curso.objects.create(
            titulo="Django Teste", descricao="Curso de teste",
            instrutor="Instrutor Teste", carga_horaria=40,
            preco="99.90", nivel="iniciante", publicado=True,
        )
        cls.curso_rascunho = Curso.objects.create(
            titulo="Python Teste", descricao="Curso de teste",
            instrutor="Instrutor Teste", carga_horaria=20,
            preco="49.90", nivel="intermediario", publicado=False,
        )
        cls.aluno = Aluno.objects.create(
            nome="Aluno Teste", email="aluno@example.com", cpf="00000000000",
        )
        cls.outro_aluno = Aluno.objects.create(
            nome="Outro Aluno", email="outro@example.com", cpf="11111111111",
        )
        cls.aula = Aula.objects.create(
            titulo="Introducao", descricao="Aula de teste", duracao_min=30,
            ordem=1, video_url="https://example.com/video", curso=cls.curso,
        )
        cls.matricula = Matricula.objects.create(
            aluno=cls.aluno, curso=cls.curso, status="ativa",
            progresso_percentual=0,
        )

    def dados_aula(self, **alteracoes):
        dados = {
            "titulo": "Segunda aula", "descricao": "Aula de teste",
            "duracao_min": 25, "ordem": 2,
            "video_url": "https://example.com/aula2", "curso": self.curso.pk,
        }
        dados.update(alteracoes)
        return dados

    def dados_matricula(self, **alteracoes):
        dados = {
            "aluno": self.outro_aluno.pk, "curso": self.curso.pk,
            "status": "ativa", "progresso_percentual": 0, "nota_final": None,
        }
        dados.update(alteracoes)
        return dados

    def conferir_ids(self, url, ids):
        resposta = self.client.get(url)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK, resposta.data)
        self.assertCountEqual([item["id"] for item in resposta.data], ids)

    def test_crud_aula(self):
        self.conferir_ids("/api/aulas/", [self.aula.pk])
        resposta = self.client.post("/api/aulas/", self.dados_aula(), format="json")
        self.assertEqual(resposta.status_code, 201, resposta.data)
        pk = resposta.data["id"]
        url = f"/api/aulas/{pk}/"
        self.assertEqual(self.client.get(url).status_code, 200)
        resposta = self.client.patch(url, {"duracao_min": 35}, format="json")
        self.assertEqual(resposta.status_code, 200, resposta.data)
        self.assertEqual(resposta.data["duracao_min"], 35)
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertFalse(Aula.objects.filter(pk=pk).exists())

    def test_validacoes_aula(self):
        casos = [
            ({"duracao_min": 0}, "duracao_min"),
            ({"ordem": 0}, "ordem"),
            ({"curso": 999999}, "curso"),
            ({"ordem": 1}, "non_field_errors"),
        ]
        for alteracoes, campo in casos:
            with self.subTest(alteracoes=alteracoes):
                resposta = self.client.post(
                    "/api/aulas/", self.dados_aula(**alteracoes), format="json"
                )
                self.assertEqual(resposta.status_code, 400, resposta.data)
                self.assertIn(campo, resposta.data)
        self.assertEqual(Aula.objects.count(), 1)

    def test_filtro_aula(self):
        self.conferir_ids(f"/api/aulas/?curso={self.curso.pk}", [self.aula.pk])
        self.conferir_ids(f"/api/aulas/?curso={self.curso_rascunho.pk}", [])

    def test_crud_matricula(self):
        self.conferir_ids("/api/matriculas/", [self.matricula.pk])
        resposta = self.client.post(
            "/api/matriculas/", self.dados_matricula(), format="json"
        )
        self.assertEqual(resposta.status_code, 201, resposta.data)
        pk = resposta.data["id"]
        url = f"/api/matriculas/{pk}/"
        self.assertEqual(self.client.get(url).status_code, 200)
        resposta = self.client.patch(
            url, {"progresso_percentual": 100, "nota_final": "9.50", "status": "concluida"},
            format="json",
        )
        self.assertEqual(resposta.status_code, 200, resposta.data)
        self.assertEqual(resposta.data["progresso_percentual"], 100)
        self.assertEqual(resposta.data["status"], "concluida")
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertFalse(Matricula.objects.filter(pk=pk).exists())

    def test_validacoes_matricula(self):
        casos = [
            ({"aluno": 999999}, "aluno"),
            ({"curso": 999999}, "curso"),
            ({"aluno": self.aluno.pk}, "non_field_errors"),
            ({"progresso_percentual": 101}, "progresso_percentual"),
            ({"progresso_percentual": -1}, "progresso_percentual"),
            ({"nota_final": "11.00"}, "nota_final"),
            ({"status": "invalido"}, "status"),
            ({"curso": self.curso_rascunho.pk}, "curso"),
        ]
        for alteracoes, campo in casos:
            with self.subTest(alteracoes=alteracoes):
                resposta = self.client.post(
                    "/api/matriculas/", self.dados_matricula(**alteracoes), format="json"
                )
                self.assertEqual(resposta.status_code, 400, resposta.data)
                self.assertIn(campo, resposta.data)
        self.assertEqual(Matricula.objects.count(), 1)

    def test_troca_curso_nao_publicado(self):
        resposta = self.client.patch(
            f"/api/matriculas/{self.matricula.pk}/",
            {"curso": self.curso_rascunho.pk}, format="json",
        )
        self.assertEqual(resposta.status_code, 400, resposta.data)
        self.assertIn("curso", resposta.data)
        self.matricula.refresh_from_db()
        self.assertEqual(self.matricula.curso_id, self.curso.pk)

    def test_filtros_matricula(self):
        casos = [
            ("", [self.matricula.pk]),
            (f"?aluno={self.aluno.pk}", [self.matricula.pk]),
            (f"?aluno={self.outro_aluno.pk}", []),
            (f"?curso={self.curso.pk}", [self.matricula.pk]),
            (f"?curso={self.curso_rascunho.pk}", []),
            ("?status=ativa", [self.matricula.pk]),
            ("?status=cancelada", []),
        ]
        for filtro, ids in casos:
            with self.subTest(filtro=filtro):
                self.conferir_ids(f"/api/matriculas/{filtro}", ids)
        resposta = self.client.get("/api/matriculas/?status=invalido")
        self.assertEqual(resposta.status_code, 400, resposta.data)

    def test_filtros_curso(self):
        self.conferir_ids(f"/api/cursos/?aluno={self.aluno.pk}", [self.curso.pk])
        self.conferir_ids(f"/api/cursos/?aluno={self.outro_aluno.pk}", [])
        self.conferir_ids(f"/api/cursos/?aula={self.aula.pk}", [self.curso.pk])
        self.conferir_ids("/api/cursos/?aula=999999", [])

    def test_filtro_aluno(self):
        self.conferir_ids(f"/api/alunos/?curso={self.curso.pk}", [self.aluno.pk])
        self.conferir_ids(f"/api/alunos/?curso={self.curso_rascunho.pk}", [])

    def test_exclusao_protegida(self):
        for recurso, objeto in [("alunos", self.aluno), ("cursos", self.curso)]:
            with self.subTest(recurso=recurso):
                resposta = self.client.delete(f"/api/{recurso}/{objeto.pk}/")
                self.assertEqual(resposta.status_code, 409, resposta.data)
                self.assertIn("error", resposta.data)
                self.assertTrue(type(objeto).objects.filter(pk=objeto.pk).exists())
        self.assertTrue(Matricula.objects.filter(pk=self.matricula.pk).exists())
        self.assertTrue(Aula.objects.filter(pk=self.aula.pk).exists())

    def test_exclusao_cascata(self):
        aula = Aula.objects.create(
            titulo="Aula temporaria", descricao="Teste", duracao_min=10,
            ordem=1, video_url="https://example.com/video", curso=self.curso_rascunho,
        )
        resposta = self.client.delete(f"/api/cursos/{self.curso_rascunho.pk}/")
        self.assertEqual(resposta.status_code, 204, resposta.data)
        self.assertFalse(Curso.objects.filter(pk=self.curso_rascunho.pk).exists())
        self.assertFalse(Aula.objects.filter(pk=aula.pk).exists())

    def test_resumo(self):
        resposta = self.client.get("/api/cursos/resumo/")
        self.assertEqual(resposta.status_code, 200, resposta.data)
        esperado = {
            "total": 2, "publicados": 1, "nao_publicados": 1,
            "total_alunos": 2, "total_aulas": 1, "total_matriculas": 1,
            "matriculas_ativas": 1, "matriculas_concluidas": 0,
            "matriculas_canceladas": 0,
        }
        for campo, valor in esperado.items():
            with self.subTest(campo=campo):
                self.assertEqual(resposta.data[campo], valor)
        por_nivel = {
            nivel.label: 1 if nivel.value in ("iniciante", "intermediario") else 0
            for nivel in Curso.Nivel
        }
        self.assertEqual(resposta.data["por_nivel"], por_nivel)
        self.assertCountEqual(resposta.data["matriculas_por_curso"], [
            {"id": self.curso.pk, "titulo": self.curso.titulo, "total_matriculas": 1},
            {"id": self.curso_rascunho.pk, "titulo": self.curso_rascunho.titulo, "total_matriculas": 0},
        ])

    def test_404_405(self):
        for recurso in ("cursos", "alunos", "aulas", "matriculas"):
            with self.subTest(recurso=recurso):
                self.assertEqual(self.client.get(f"/api/{recurso}/999999/").status_code, 404)
        self.assertEqual(self.client.post("/api/cursos/resumo/", {}, format="json").status_code, 405)

    def test_validacao_id_filtro(self):
        for recurso, campo in [("cursos", "aluno"), ("alunos", "curso"),
                               ("aulas", "curso"), ("matriculas", "aluno")]:
            for valor in ("abc", "0", "-1"):
                with self.subTest(recurso=recurso, valor=valor):
                    resposta = self.client.get(f"/api/{recurso}/?{campo}={valor}")
                    self.assertEqual(resposta.status_code, 400, resposta.data)
                    self.assertIn(campo, resposta.data)


class AlunoAPITestCase(APITestCase):
    url = "/api/alunos/"

    @classmethod
    def setUpTestData(cls):
        cls.aluno = Aluno.objects.create(
            nome="Ana Souza", email="ana@example.com", cpf="12345678901",
        )

    def dados_aluno(self, **alteracoes):
        dados = {
            "nome": "Bruno Lima",
            "email": "bruno@example.com",
            "cpf": "98765432100",
        }
        dados.update(alteracoes)
        return dados

    # ---------- CRUD ----------

    def test_listar_alunos(self):
        resposta = self.client.get(self.url)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    def test_cadastrar_aluno(self):
        resposta = self.client.post(self.url, self.dados_aluno(), format="json")
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED, resposta.data)
        self.assertEqual(resposta.data["nome"], "Bruno Lima")
        self.assertIn("data_cadastro", resposta.data)
        self.assertEqual(resposta.data["cursos"], [])
        self.assertEqual(Aluno.objects.count(), 2)

    def test_consultar_aluno(self):
        resposta = self.client.get(f"{self.url}{self.aluno.pk}/")
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["email"], "ana@example.com")

    def test_atualizar_aluno_put(self):
        dados = self.dados_aluno(nome="Ana Souza Lima", email="ana.lima@example.com",
                                 cpf="12345678901")
        resposta = self.client.put(f"{self.url}{self.aluno.pk}/", dados, format="json")
        self.assertEqual(resposta.status_code, status.HTTP_200_OK, resposta.data)
        self.aluno.refresh_from_db()
        self.assertEqual(self.aluno.nome, "Ana Souza Lima")

    def test_atualizar_aluno_patch(self):
        resposta = self.client.patch(
            f"{self.url}{self.aluno.pk}/", {"nome": "Ana S."}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK, resposta.data)
        self.assertEqual(resposta.data["nome"], "Ana S.")

    def test_excluir_aluno_sem_matricula(self):
        resposta = self.client.delete(f"{self.url}{self.aluno.pk}/")
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Aluno.objects.filter(pk=self.aluno.pk).exists())

    def test_aluno_inexistente_devolve_404(self):
        for metodo in ("get", "put", "patch", "delete"):
            with self.subTest(metodo=metodo):
                resposta = getattr(self.client, metodo)(f"{self.url}999999/", {}, format="json")
                self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)

    # ---------- Validacoes ----------

    def test_campos_obrigatorios(self):
        for campo in ("nome", "email", "cpf"):
            with self.subTest(campo=campo):
                dados = self.dados_aluno()
                dados.pop(campo)
                resposta = self.client.post(self.url, dados, format="json")
                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn(campo, resposta.data)
        self.assertEqual(Aluno.objects.count(), 1)

    def test_email_duplicado(self):
        resposta = self.client.post(
            self.url, self.dados_aluno(email="ana@example.com"), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", resposta.data)

    def test_cpf_duplicado(self):
        resposta = self.client.post(
            self.url, self.dados_aluno(cpf="12345678901"), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("cpf", resposta.data)

    def test_email_invalido(self):
        resposta = self.client.post(
            self.url, self.dados_aluno(email="email-sem-arroba"), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", resposta.data)

    def test_cpf_invalido(self):
        for cpf in ("123", "123456789012", "123.456.789", "abcdefghijk"):
            with self.subTest(cpf=cpf):
                resposta = self.client.post(
                    self.url, self.dados_aluno(cpf=cpf), format="json"
                )
                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn("cpf", resposta.data)
        self.assertEqual(Aluno.objects.count(), 1)

    def test_cursos_e_somente_leitura(self):
        resposta = self.client.post(
            self.url, self.dados_aluno(cursos=[1]), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED, resposta.data)
        self.assertEqual(resposta.data["cursos"], [])

    def test_buscar_aluno_por_nome(self):
        Aluno.objects.create(nome="Carlos", email="c@example.com", cpf="11122233344")
        resposta = self.client.get(self.url, {"search": "Ana"})
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual([a["nome"] for a in resposta.data], ["Ana Souza"])


class IntegridadeAPITestCase(APITestCase):

    @classmethod
    def setUpTestData(cls):
        cls.curso = Curso.objects.create(
            titulo="Django Teste", descricao="Curso de teste",
            instrutor="Instrutor", carga_horaria=40, preco="99.90",
            publicado=True,
        )
        cls.aluno = Aluno.objects.create(
            nome="Ana Souza", email="ana@example.com", cpf="12345678901",
        )

    def dados_aula(self, **alteracoes):
        dados = {
            "titulo": "Aula 1", "descricao": "Primeira aula", "duracao_min": 20,
            "ordem": 1, "video_url": "https://example.com/aula1",
            "curso": self.curso.pk,
        }
        dados.update(alteracoes)
        return dados

    def dados_matricula(self, **alteracoes):
        dados = {"aluno": self.aluno.pk, "curso": self.curso.pk}
        dados.update(alteracoes)
        return dados

    # ---------- Campos obrigatorios ----------

    def test_campos_obrigatorios_aula(self):
        for campo in ("titulo", "descricao", "duracao_min", "ordem", "video_url", "curso"):
            with self.subTest(campo=campo):
                dados = self.dados_aula()
                dados.pop(campo)
                resposta = self.client.post("/api/aulas/", dados, format="json")
                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn(campo, resposta.data)
        self.assertEqual(Aula.objects.count(), 0)

    def test_campos_obrigatorios_matricula(self):
        for campo in ("aluno", "curso"):
            with self.subTest(campo=campo):
                dados = self.dados_matricula()
                dados.pop(campo)
                resposta = self.client.post("/api/matriculas/", dados, format="json")
                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Matricula.objects.count(), 0)

    def test_url_do_video_invalida(self):
        resposta = self.client.post(
            "/api/aulas/", self.dados_aula(video_url="nao-e-url"), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("video_url", resposta.data)

    def test_mesma_ordem_em_cursos_diferentes_e_permitida(self):
        outro = Curso.objects.create(
            titulo="Outro", descricao="x", instrutor="y", carga_horaria=10, preco="0",
        )
        Aula.objects.create(**{**self.dados_aula(), "curso": self.curso})
        resposta = self.client.post(
            "/api/aulas/", self.dados_aula(curso=outro.pk), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED, resposta.data)

    # ---------- Limites de progresso e nota ----------

    def test_limites_validos_de_progresso_e_nota(self):
        casos = [
            {"progresso_percentual": 0, "nota_final": "0.00"},
            {"progresso_percentual": 100, "nota_final": "10.00"},
        ]
        for i, alteracoes in enumerate(casos):
            with self.subTest(alteracoes=alteracoes):
                aluno = Aluno.objects.create(
                    nome=f"Aluno {i}", email=f"a{i}@example.com", cpf=f"0000000000{i}",
                )
                resposta = self.client.post(
                    "/api/matriculas/",
                    self.dados_matricula(aluno=aluno.pk, **alteracoes),
                    format="json",
                )
                self.assertEqual(resposta.status_code, status.HTTP_201_CREATED, resposta.data)

    def test_matricula_comeca_ativa_com_progresso_zero(self):
        resposta = self.client.post("/api/matriculas/", self.dados_matricula(), format="json")
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED, resposta.data)
        self.assertEqual(resposta.data["status"], "ativa")
        self.assertEqual(resposta.data["progresso_percentual"], 0)
        self.assertIsNone(resposta.data["nota_final"])

    # ---------- Publicacao de cursos ----------

    def test_curso_publicado_passa_a_aceitar_matricula(self):
        rascunho = Curso.objects.create(
            titulo="Rascunho", descricao="Curso em preparo", instrutor="y",
            carga_horaria=10, preco="0",
        )
        resposta = self.client.post(
            "/api/matriculas/", self.dados_matricula(curso=rascunho.pk), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

        resposta = self.client.post(f"/api/cursos/{rascunho.pk}/publicar/")
        self.assertEqual(resposta.status_code, status.HTTP_200_OK, resposta.data)
        self.assertTrue(resposta.data["publicado"])

        resposta = self.client.post(
            "/api/matriculas/", self.dados_matricula(curso=rascunho.pk), format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED, resposta.data)

    def test_curso_mostra_aulas_alunos_e_matriculas(self):
        aula = Aula.objects.create(**{**self.dados_aula(), "curso": self.curso})
        matricula = Matricula.objects.create(aluno=self.aluno, curso=self.curso)
        resposta = self.client.get(f"/api/cursos/{self.curso.pk}/")
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual([a["id"] for a in resposta.data["aulas"]], [aula.pk])
        self.assertEqual(resposta.data["alunos"], [self.aluno.pk])
        self.assertEqual(resposta.data["matriculas"], [matricula.pk])

    # ---------- Integridade (PROTECT / CASCADE) ----------

    def test_aluno_pode_ser_excluido_depois_de_remover_matricula(self):
        matricula = Matricula.objects.create(aluno=self.aluno, curso=self.curso)
        resposta = self.client.delete(f"/api/alunos/{self.aluno.pk}/")
        self.assertEqual(resposta.status_code, status.HTTP_409_CONFLICT)

        resposta = self.client.delete(f"/api/matriculas/{matricula.pk}/")
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)

        resposta = self.client.delete(f"/api/alunos/{self.aluno.pk}/")
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Aluno.objects.filter(pk=self.aluno.pk).exists())

    def test_curso_com_aulas_e_matricula_nao_perde_aulas(self):
        aula = Aula.objects.create(**{**self.dados_aula(), "curso": self.curso})
        Matricula.objects.create(aluno=self.aluno, curso=self.curso)
        resposta = self.client.delete(f"/api/cursos/{self.curso.pk}/")
        self.assertEqual(resposta.status_code, status.HTTP_409_CONFLICT)
        self.assertIn("error", resposta.data)
        self.assertTrue(Aula.objects.filter(pk=aula.pk).exists())

    # ---------- Status HTTP 405 ----------

    def test_metodos_nao_permitidos(self):
        casos = [
            ("put", "/api/alunos/"),
            ("delete", "/api/aulas/"),
            ("patch", "/api/matriculas/"),
            ("get", f"/api/cursos/{self.curso.pk}/publicar/"),
        ]
        for metodo, url in casos:
            with self.subTest(metodo=metodo, url=url):
                resposta = getattr(self.client, metodo)(url, {}, format="json")
                self.assertEqual(resposta.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
