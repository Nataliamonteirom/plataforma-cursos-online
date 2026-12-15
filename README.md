# Plataforma de Cursos Online

**Grupo 32**

## 1. Apresentação

A Plataforma de Cursos Online é uma API REST destinada ao gerenciamento de cursos, alunos, aulas e matrículas. Na primeira entrega, o projeto contemplava o gerenciamento de cursos com SQLite. Na segunda entrega, o banco foi migrado para MySQL 8.0, executado em Docker, e a aplicação passou a incluir três novas entidades e seus relacionamentos.

O projeto aplica conceitos de desenvolvimento Back-end, modelagem relacional, integridade referencial, validação de dados, controle de versão, desenvolvimento colaborativo e qualidade de software.

## 2. Objetivo

Facilitar o gerenciamento de cursos online, permitindo cadastrar, consultar, atualizar, excluir e publicar cursos, organizar suas aulas, cadastrar alunos e acompanhar matrículas, progresso e notas. A API também disponibiliza buscas, filtros, ordenações e indicadores resumidos.

## 3. Integrantes e responsabilidades

| Integrante | Responsabilidade no grupo |
|---|---|
| Natalia | Liderança, integração, Docker, MySQL, revisão e finalização da documentação |
| Lohana | Modelagem de dados, relacionamentos, migrations, admin e diagrama ER |
| Fernando | Desenvolvimento da API REST, serializers, ViewSets e rotas |
| Joaquim | Qualidade, testes automatizados e validação em clone limpo |
| Tarcio | Documentação do projeto (responsabilidade atribuída) |

## 4. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3 | Linguagem de programação |
| Django | Framework Back-end e painel administrativo |
| Django REST Framework (DRF) | Desenvolvimento e testes da API REST |
| MySQL 8.0 | Banco de dados relacional da segunda entrega |
| Docker e Docker Compose | Provisionamento do banco em container |
| Django ORM | Mapeamento dos models para tabelas e consultas ao banco |
| mysqlclient | Driver de conexão do Django com MySQL |
| python-dotenv | Leitura das variáveis do arquivo `.env` |
| DBeaver | Inspeção das tabelas e dos relacionamentos do banco |
| Git e GitHub | Controle de versão, colaboração e revisão por Pull Requests |

## 5. Funcionalidades

- CRUD (cadastro, consulta, atualização e exclusão) de cursos, alunos, aulas e matrículas.
- Publicação de cursos mediante validação de descrição e carga horária.
- Organização de aulas por curso e ordem de exibição.
- Associação de alunos a cursos por meio de matrículas, com status, progresso e nota final.
- Busca, filtros e ordenação nas listagens.
- Resumo da plataforma com contagens gerais e matrículas por curso.
- Gerenciamento das quatro entidades pelo Django Admin.
- Validação de dados e proteção da integridade dos relacionamentos.

## 6. Modelagem do banco de dados

As quatro entidades são representadas pelo Django ORM. As tabelas correspondentes no MySQL são `cursos_curso`, `cursos_aluno`, `cursos_aula` e `cursos_matricula`.

### 6.1. Curso

| Campo | Tipo Django | Descrição / restrição |
|---|---|---|
| id | Chave primária automática | Identificador único |
| titulo | CharField(150) | Título do curso |
| descricao | TextField | Descrição; pode estar vazia antes da publicação |
| instrutor | CharField(120) | Nome do instrutor |
| carga_horaria | PositiveIntegerField | Mínimo de 1 hora |
| preco | DecimalField(8, 2) | Valor maior ou igual a zero |
| nivel | CharField com choices | `iniciante`, `intermediario` ou `avancado`; padrão `iniciante` |
| publicado | BooleanField | Padrão `False` |
| criado_em | DateTimeField | Data e hora de criação automática |

Ordenação padrão: `-criado_em`, `titulo`. O instrutor permanece como campo textual; não é uma entidade separada.

### 6.2. Aluno

| Campo | Tipo Django | Descrição / restrição |
|---|---|---|
| id | Chave primária automática | Identificador único |
| nome | CharField(120) | Nome do aluno |
| email | EmailField | E-mail único |
| cpf | CharField(11) | CPF único; API exige 11 dígitos ASCII numéricos |
| data_cadastro | DateField | Data de cadastro automática |
| cursos | ManyToManyField | Relação com Curso através de Matricula (`through`); não cria coluna própria na tabela de alunos |

Ordenação padrão: `nome`.

### 6.3. Aula

| Campo | Tipo Django | Descrição / restrição |
|---|---|---|
| id | Chave primária automática | Identificador único |
| titulo | CharField(150) | Título da aula |
| descricao | TextField | Descrição da aula |
| duracao_min | PositiveIntegerField | Duração em minutos; API exige valor maior que zero |
| ordem | PositiveIntegerField | Posição da aula; API exige valor maior que zero |
| video_url | URLField | Endereço do vídeo |
| curso | ForeignKey(Curso) | Curso ao qual a aula pertence; `CASCADE` |

Ordenação padrão: `curso`, `ordem`. A restrição `UniqueConstraint` sobre `curso` e `ordem` impede duas aulas com a mesma posição no mesmo curso, mas permite posições iguais em cursos diferentes.

### 6.4. Matricula

| Campo | Tipo Django | Descrição / restrição |
|---|---|---|
| id | Chave primária automática | Identificador único |
| aluno | ForeignKey(Aluno) | Aluno matriculado; `PROTECT` |
| curso | ForeignKey(Curso) | Curso da matrícula; `PROTECT` |
| data_matricula | DateTimeField | Data e hora automáticas |
| status | CharField com choices | `ativa`, `concluida` ou `cancelada`; padrão `ativa` |
| progresso_percentual | PositiveIntegerField | Padrão 0; API limita a 0–100 |
| nota_final | DecimalField(4, 2) | Opcional; aceita nulo; API limita a 0–10 |

Ordenação padrão do model: `-data_matricula`, `aluno`. A restrição `UniqueConstraint` sobre `aluno` e `curso` impede matrículas duplicadas para a mesma combinação.

### 6.5. Relacionamentos e integridade

| Relacionamento | Cardinalidade | `related_name` | `on_delete` | Justificativa |
|---|---|---|---|---|
| Aula → Curso | N:1 | `aulas` | `CASCADE` | A aula depende do curso e pode ser removida junto com ele, quando não houver matrícula protegendo o curso. |
| Matricula → Aluno | N:1 | `matriculas` | `PROTECT` | Impede excluir alunos com matrículas existentes, preservando o vínculo. |
| Matricula → Curso | N:1 | `matriculas` | `PROTECT` | Impede excluir cursos com matrículas existentes. |
| Aluno ↔ Curso | N:N | `alunos` | Definido nas FKs de Matricula | A relação utiliza `through="Matricula"`, pois possui dados próprios, como data, status, progresso e nota. |

`ForeignKey` representa uma chave estrangeira no banco. `related_name` permite acessar o relacionamento inverso no ORM. `CASCADE` e `PROTECT` são comportamentos de exclusão aplicados pelo Django ORM. Na API, tentativas de exclusão protegida são tratadas como HTTP 409, e os registros permanecem no banco.

Os models possuem `__str__` para representação textual e `Meta.ordering` para ordenação. As migrations foram versionadas e aplicadas ao MySQL.

### Restrições de unicidade

| Entidade | Restrição no banco |
|---|---|
| Aluno | `unique=True` em `email` e `cpf` |
| Aula | `UniqueConstraint` para a combinação de `curso` e `ordem` (`unique_aula_curso_ordem`) |
| Matricula | `UniqueConstraint` para a combinação de `aluno` e `curso` (`unique_matricula_aluno_curso`) |

### 6.6. Diagrama entidade-relacionamento (ER)

![Diagrama ER da plataforma](docs/diagrama-er.png)

O arquivo-fonte do diagrama está disponível em [docs/diagrama-er.mmd](docs/diagrama-er.mmd). A tabela intermediária Matricula implementa a relação N:N entre Aluno e Curso; Aula pertence a um único Curso.

## 7. Estrutura de pastas

```text
plataforma-cursos-online/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── cursos/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── test_api_v2.py
├── docker/
│   └── init/
│       └── 01-permissoes-testes.sql
├── docs/
│   ├── diagrama-er.mmd
│   ├── diagrama-er.png
│   └── evidencias-v2/
├── evidencias/
├── postman/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── manage.py
├── requirements.txt
└── README.md
```

- `config/`: configurações do projeto Django e rotas principais.
- `cursos/`: models, admin, serializers, ViewSets, rotas, migrations e testes.
- `docker/init/`: scripts de inicialização do MySQL, incluindo permissões do banco de testes.
- `docs/`: diagrama ER e evidências da segunda entrega.
- `evidencias/` e `postman/`: materiais da primeira entrega.
- `.env.example`: modelo das variáveis de ambiente, sem credenciais reais.
- `docker-compose.yml`: configuração do serviço MySQL.
- `requirements.txt`: dependências Python do projeto.

## 8. Instalação e execução do zero

### 8.1. Pré-requisitos

- Python 3 compatível com as dependências do projeto e pip.
- Git.
- Docker Desktop ou Docker Engine com Docker Compose v2, em execução.
- DBeaver (para inspeção do banco; não é necessário para rodar a API).

No Linux, se o `mysqlclient` precisar ser compilado, instale as dependências de compilação e as bibliotecas de desenvolvimento do cliente MySQL/MariaDB da sua distribuição. Não é necessário instalar um servidor MySQL nativo.

### 8.2. Clonar o repositório

```bash
git clone https://github.com/Nataliamonteirom/plataforma-cursos-online.git
cd plataforma-cursos-online
git switch main
```

A branch `main` é a versão destinada à entrega final. Durante o desenvolvimento, a equipe utiliza `develop` para integração.

### 8.3. Configurar as variáveis de ambiente

Windows (PowerShell):

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Abra o `.env` local e substitua as senhas de exemplo por senhas próprias. Mantenha os valores de `MYSQL_DATABASE` e `DB_NAME` iguais, `MYSQL_USER` e `DB_USER` iguais, e `MYSQL_PASSWORD` e `DB_PASSWORD` iguais. A senha de root é independente. Exemplo de estrutura (valores fictícios):

```dotenv
MYSQL_ROOT_PASSWORD=troque_esta_senha_root
MYSQL_DATABASE=desafio_db
MYSQL_USER=desafio_user
MYSQL_PASSWORD=troque_esta_senha
MYSQL_PORT=3306

DB_NAME=desafio_db
DB_USER=desafio_user
DB_PASSWORD=troque_esta_senha
DB_HOST=127.0.0.1
DB_PORT=3306
```

O nome padrão do banco e do usuário deve ser mantido para que o script versionado de permissões dos testes funcione sem ajustes. Se esses nomes forem alterados, adapte também o script e as permissões correspondentes. O Django se conecta com um usuário próprio da aplicação, não com `root`. Não versione o `.env`, senhas reais ou o ambiente virtual.

### 8.4. Subir o MySQL com Docker

Com o Docker em execução:

```bash
docker compose up -d
docker compose ps
```

Aguarde até o serviço `db`, container `mysql-desafio`, apresentar status `healthy`. A imagem utilizada é `mysql:8.0`, com volume nomeado `mysql_data`, healthcheck e charset `utf8mb4`. A porta padrão publicada é 3306.

![Container MySQL em execução e saudável](docs/evidencias-v2/docker-healthy.png)

O arquivo `docker/init/01-permissoes-testes.sql` configura as permissões do usuário de aplicação para o banco de testes padrão. Scripts de inicialização são executados na criação inicial do volume; alterar o `.env` não redefine credenciais de um banco já inicializado. Não remova volumes existentes para corrigir problemas de configuração, pois isso pode apagar os dados.

### 8.5. Criar e ativar o ambiente virtual

```bash
python -m venv venv
```

Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 8.6. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 8.7. Verificar o Django e aplicar as migrations

O `settings.py` utiliza o backend `django.db.backends.mysql`, lê as variáveis de ambiente e configura o charset `utf8mb4`.

```bash
python manage.py check
python manage.py migrate
python manage.py makemigrations --check --dry-run
python manage.py showmigrations cursos
```

O resultado esperado é ausência de problemas no `check`, `No changes detected` e as migrations de `cursos` aplicadas (`[X]`).

As migrations `0001` e `0002` correspondem à modelagem e às validações da primeira entrega. As migrations `0003` e `0004` introduzem as novas entidades e consolidam os ajustes de campos e relacionamentos da segunda entrega. As quatro foram aplicadas ao MySQL. O comando `makemigrations --check --dry-run` verifica se os models possuem alterações ainda não registradas em migrations, sem criar novos arquivos.

![Verificação do Django e das migrations](docs/evidencias-v2/django-migracoes.png)

### 8.8. Criar um superusuário

```bash
python manage.py createsuperuser
```

Informe as credenciais solicitadas. Não publique a senha do superusuário.

### 8.9. Executar os testes

```bash
python manage.py test cursos -v 2
```

O Django cria um banco de testes separado, por padrão `test_desafio_db`, e o remove ao término da execução. Os 69 testes da suíte integrada devem passar.

### 8.10. Iniciar o servidor

```bash
python manage.py runserver
```

| Recurso | Endereço local |
|---|---|
| API Root | http://127.0.0.1:8000/api/ |
| Cursos | http://127.0.0.1:8000/api/cursos/ |
| Alunos | http://127.0.0.1:8000/api/alunos/ |
| Aulas | http://127.0.0.1:8000/api/aulas/ |
| Matrículas | http://127.0.0.1:8000/api/matriculas/ |
| Resumo | http://127.0.0.1:8000/api/cursos/resumo/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

Para parar o servidor, use `Ctrl+C`. Para parar o container sem apagar seus dados, execute `docker compose stop`.

## 9. Conexão e inspeção do banco pelo DBeaver

Crie uma conexão MySQL com host `127.0.0.1`, porta correspondente a `MYSQL_PORT` (padrão 3306), banco `desafio_db`, usuário `desafio_user` e a senha local de `MYSQL_PASSWORD`. Use **Test Connection** e, após aplicar as migrations, confira as tabelas do banco.

### 9.1. Conexão, tabelas e charset

![DBeaver conectado ao MySQL com as tabelas do projeto](docs/evidencias-v2/dbeaver-tabelas.png)

### 9.2. Diagrama físico (View Diagram)

![Diagrama físico das tabelas no DBeaver](docs/evidencias-v2/dbeaver-diagrama.png)

As chaves estrangeiras `curso_id` em Aula e `aluno_id` e `curso_id` em Matricula ligam as quatro tabelas da aplicação. As tabelas adicionais são utilizadas pelo Django para suas funcionalidades internas.

## 10. Documentação da API

URL base: `http://127.0.0.1:8000/api/`.

Os quatro ViewSets utilizam `ModelViewSet` e são registrados no `DefaultRouter`. Os serializers declaram seus campos e campos somente para leitura explicitamente. As requisições com corpo JSON utilizam `Content-Type: application/json`.

![Recursos registrados na API Root](docs/evidencias-v2/api-root.png)

### 10.1. Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/api/` | Lista os recursos |
| GET | `/api/cursos/` | Lista cursos |
| POST | `/api/cursos/` | Cadastra curso |
| GET | `/api/cursos/{id}/` | Consulta curso |
| PUT / PATCH | `/api/cursos/{id}/` | Atualiza curso (completa/parcialmente) |
| DELETE | `/api/cursos/{id}/` | Exclui curso quando permitido |
| POST | `/api/cursos/{id}/publicar/` | Publica curso |
| GET | `/api/cursos/resumo/` | Retorna indicadores da plataforma |
| GET | `/api/alunos/` | Lista alunos |
| POST | `/api/alunos/` | Cadastra aluno |
| GET | `/api/alunos/{id}/` | Consulta aluno |
| PUT / PATCH | `/api/alunos/{id}/` | Atualiza aluno |
| DELETE | `/api/alunos/{id}/` | Exclui aluno quando permitido |
| GET | `/api/aulas/` | Lista aulas |
| POST | `/api/aulas/` | Cadastra aula |
| GET | `/api/aulas/{id}/` | Consulta aula |
| PUT / PATCH | `/api/aulas/{id}/` | Atualiza aula |
| DELETE | `/api/aulas/{id}/` | Exclui aula |
| GET | `/api/matriculas/` | Lista matrículas |
| POST | `/api/matriculas/` | Cadastra matrícula |
| GET | `/api/matriculas/{id}/` | Consulta matrícula |
| PUT / PATCH | `/api/matriculas/{id}/` | Atualiza matrícula |
| DELETE | `/api/matriculas/{id}/` | Exclui matrícula |

`PUT` realiza atualização completa dos campos editáveis; `PATCH` atualiza apenas os campos informados. Substitua `{id}` pelo identificador real retornado pela API.

### 10.2. Curso — criação e representação

`POST /api/cursos/`

```json
{
  "titulo": "Introdução ao Python",
  "descricao": "Curso de programação para iniciantes.",
  "instrutor": "Maria Silva",
  "carga_horaria": 40,
  "preco": "99.90",
  "nivel": "iniciante"
}
```

Resposta ilustrativa — HTTP 201:

```json
{
  "id": 1,
  "titulo": "Introdução ao Python",
  "descricao": "Curso de programação para iniciantes.",
  "instrutor": "Maria Silva",
  "carga_horaria": 40,
  "nivel": "iniciante",
  "preco": "99.90",
  "publicado": false,
  "criado_em": "2026-12-14T10:00:00-03:00",
  "aulas": [],
  "alunos": [],
  "matriculas": []
}
```

No tema do Grupo 32, Curso é o recurso principal e não possui FK obrigatória para as novas entidades. Os vínculos são definidos em Aula e Matricula e expostos no CursoSerializer pelos relacionamentos inversos `aulas`, `alunos` e `matriculas`, todos somente para leitura. `aulas` contém objetos serializados, enquanto `alunos` e `matriculas` contêm IDs. Os relacionamentos são escritos pelos endpoints das entidades correspondentes.

Exemplo de atualização parcial: `PATCH /api/cursos/1/` com `{"preco": "79.90"}`.

### 10.3. Aluno — criação e representação

`POST /api/alunos/`

```json
{
  "nome": "Aluno Teste",
  "email": "aluno@example.com",
  "cpf": "00000000000"
}
```

Resposta ilustrativa — HTTP 201:

```json
{
  "id": 1,
  "nome": "Aluno Teste",
  "email": "aluno@example.com",
  "cpf": "00000000000",
  "data_cadastro": "2026-12-14",
  "cursos": []
}
```

Os dados são fictícios. A lista `cursos` é somente leitura e passa a conter os IDs dos cursos associados após a criação de matrículas.

### 10.4. Aula — criação e representação

`POST /api/aulas/`

```json
{
  "titulo": "Introdução ao Python",
  "descricao": "Conceitos iniciais de programação.",
  "duracao_min": 30,
  "ordem": 1,
  "video_url": "https://example.com/video",
  "curso": 1
}
```

Resposta ilustrativa — HTTP 201:

```json
{
  "id": 1,
  "titulo": "Introdução ao Python",
  "descricao": "Conceitos iniciais de programação.",
  "duracao_min": 30,
  "ordem": 1,
  "video_url": "https://example.com/video",
  "curso": 1
}
```

O campo `curso` recebe e retorna a chave primária de um curso existente. O endereço de vídeo é apenas ilustrativo.

### 10.5. Matricula — criação e representação

Publique o curso primeiro com `POST /api/cursos/1/publicar/`. Em seguida, utilize `POST /api/matriculas/`:

```json
{
  "aluno": 1,
  "curso": 1,
  "status": "ativa",
  "progresso_percentual": 0,
  "nota_final": null
}
```

Resposta ilustrativa — HTTP 201:

```json
{
  "id": 1,
  "aluno": 1,
  "curso": 1,
  "data_matricula": "2026-12-14T10:30:00-03:00",
  "status": "ativa",
  "progresso_percentual": 0,
  "nota_final": null
}
```

Os campos `aluno` e `curso` recebem e retornam IDs existentes. A data é gerada automaticamente. Exemplo de atualização parcial: `PATCH /api/matriculas/1/` com `{"progresso_percentual": 100, "status": "concluida", "nota_final": "9.50"}`.

Após os cadastros, `GET /api/cursos/1/` apresenta os campos do curso, `publicado: true`, a aula serializada na lista `aulas`, `alunos: [1]` e `matriculas: [1]` (considerando os IDs ilustrativos acima).

Exemplo completo de resposta do recurso principal com os relacionamentos — HTTP 200 (`GET /api/cursos/1/`):

```json
{
  "id": 1,
  "titulo": "Introdução ao Python",
  "descricao": "Curso de programação para iniciantes.",
  "instrutor": "Maria Silva",
  "carga_horaria": 40,
  "nivel": "iniciante",
  "preco": "99.90",
  "publicado": true,
  "criado_em": "2026-12-14T10:00:00-03:00",
  "aulas": [
    {
      "id": 1,
      "titulo": "Introdução ao Python",
      "descricao": "Conceitos iniciais de programação.",
      "duracao_min": 30,
      "ordem": 1,
      "video_url": "https://example.com/video",
      "curso": 1
    }
  ],
  "alunos": [1],
  "matriculas": [1]
}
```

Nesse exemplo, o curso não recebe uma chave estrangeira diretamente: as entidades dependentes registram suas próprias FKs, e a API do curso retorna os vínculos existentes.

### 10.6. Sequência de demonstração

1. Cadastre um curso e um aluno.
2. Cadastre uma aula vinculada ao curso.
3. Publique o curso.
4. Cadastre a matrícula usando os IDs retornados.
5. Consulte o curso e os filtros por relacionamento.
6. Consulte o resumo.
7. Tente excluir o curso ou o aluno matriculado para verificar o HTTP 409.

Utilize registros fictícios de teste; os IDs reais podem ser diferentes dos exemplos.

## 11. Filtros, busca e ordenação

### 11.1. Filtros por campo e relacionamento

| Requisição GET | Resultado |
|---|---|
| `/api/cursos/?nivel=iniciante` | Cursos de nível iniciante |
| `/api/cursos/?nivel=intermediario` | Cursos intermediários |
| `/api/cursos/?nivel=avancado` | Cursos avançados |
| `/api/cursos/?publicado=true` | Cursos publicados |
| `/api/cursos/?publicado=false` | Cursos não publicados |
| `/api/cursos/?nivel=iniciante&publicado=true` | Combinação de filtros |
| `/api/cursos/?aluno=1` | Cursos relacionados ao aluno 1 |
| `/api/cursos/?aula=1` | Curso relacionado à aula 1 |
| `/api/alunos/?curso=1` | Alunos relacionados ao curso 1 |
| `/api/aulas/?curso=1` | Aulas do curso 1 |
| `/api/matriculas/?aluno=1` | Matrículas do aluno 1 |
| `/api/matriculas/?curso=1` | Matrículas do curso 1 |
| `/api/matriculas/?status=ativa` | Matrículas ativas |

Os outros valores válidos para status são `concluida` e `cancelada`. IDs de filtro devem ser inteiros positivos; filtros inválidos retornam HTTP 400. Um filtro com ID válido sem correspondência retorna HTTP 200 e lista vazia. IDs inexistentes em campos de relacionamento de uma requisição de cadastro retornam HTTP 400.

### 11.2. Busca e ordenação

| Entidade | Campos de busca (`search`) | Campos aceitos em `ordering` |
|---|---|---|
| Curso | titulo, descricao, instrutor | titulo, nivel, carga_horaria, criado_em |
| Aluno | nome, email, cpf | nome, data_cadastro |
| Aula | titulo, descricao | titulo, ordem, duracao_min |
| Matricula | nome e e-mail do aluno, título do curso | data_matricula, progresso_percentual, nota_final, status |

Exemplos:

```http
GET /api/cursos/?search=Python
GET /api/cursos/?search=Maria
GET /api/cursos/?ordering=carga_horaria
GET /api/cursos/?ordering=-carga_horaria
GET /api/alunos/?search=Ana
GET /api/aulas/?curso=1&ordering=ordem
GET /api/matriculas/?ordering=-progresso_percentual
```

O prefixo `-` indica ordenação decrescente. Os ViewSets de Curso e Aluno utilizam `prefetch_related` nos relacionamentos apresentados nas respostas para reduzir consultas adicionais.

## 12. Publicação de cursos

`POST /api/cursos/{id}/publicar/`

Para publicar, o curso precisa ter descrição não vazia e carga horária maior que zero. Se as condições forem atendidas, a API retorna HTTP 200 e `publicado: true`. Caso contrário, retorna HTTP 400 com mensagem de erro.

O campo `publicado` é somente leitura no CRUD da API. A publicação ocorre pela ação específica. A API não permite remover a descrição de um curso publicado. A regra de matrícula exige curso publicado para criação de novas matrículas e para troca de curso em uma matrícula existente.

## 13. Resumo da plataforma e consulta agregada

`GET /api/cursos/resumo/`

A segunda entrega preserva os nomes dos quatro campos originais e inclui totais de alunos, aulas e matrículas, distribuição de matrículas por status e matrículas por curso. Exemplo ilustrativo após os cadastros anteriores, com a matrícula ainda ativa:

```json
{
  "total": 1,
  "publicados": 1,
  "nao_publicados": 0,
  "por_nivel": {
    "Iniciante": 1,
    "Intermediario": 0,
    "Avancado": 0
  },
  "total_alunos": 1,
  "total_aulas": 1,
  "total_matriculas": 1,
  "matriculas_ativas": 1,
  "matriculas_concluidas": 0,
  "matriculas_canceladas": 0,
  "matriculas_por_curso": [
    {
      "id": 1,
      "titulo": "Introdução ao Python",
      "total_matriculas": 1
    }
  ]
}
```

Os rótulos de nível são os definidos em `Curso.Nivel`. O resumo utiliza uma consulta agregada do ORM, contemplando o recurso opcional de pontuação extra:

```python
cursos.annotate(
    total_matriculas=Count("matriculas")
).values("id", "titulo", "total_matriculas").order_by("id")
```

`annotate` acrescenta uma contagem de matrículas a cada curso, inclusive cursos sem matrículas, e `Count` realiza a agregação no banco de dados.

## 14. Regras de negócio e validações

| Entidade | Regra |
|---|---|
| Curso | Título e instrutor obrigatórios, com limites de tamanho; carga horária ≥ 1; preço ≥ 0; nível válido. Cursos gratuitos são permitidos. |
| Curso | Publicação inicial falsa; descrição obrigatória para publicar e não removível pela API após publicação. |
| Aluno | Nome, e-mail e CPF obrigatórios; e-mail com formato válido; e-mail e CPF únicos; CPF com 11 dígitos numéricos na API (não há validação de dígitos verificadores). |
| Aula | Campos obrigatórios; duração e ordem positivas na API; URL válida; curso existente; ordem única por curso. |
| Matricula | Aluno e curso existentes; matrícula única por aluno e curso; status válido; progresso entre 0 e 100 e nota opcional entre 0 e 10 na API. |
| Matricula | Nova matrícula e troca de curso exigem curso publicado; atualizações de outros campos permanecem permitidas. |
| Relacionamentos | Alunos e cursos com matrículas não podem ser excluídos; cursos sem matrículas podem ser excluídos juntamente com suas aulas. |

Os validadores de carga horária e preço do Curso estão também na modelagem (`MinValueValidator`). As restrições de unicidade são aplicadas no banco e tratadas pelos serializers. Outras regras, como os limites de progresso e a publicação para matrícula, são aplicadas na API; não devem ser confundidas com restrições SQL de banco.

## 15. Códigos de resposta HTTP

| Código | Status | Descrição |
|---|---|---|
| 200 | OK | Consulta ou atualização realizada |
| 201 | Created | Registro criado |
| 204 | No Content | Registro excluído |
| 400 | Bad Request | Dados inválidos, duplicidade, FK inexistente ou regra de negócio não atendida |
| 404 | Not Found | Registro solicitado não encontrado |
| 405 | Method Not Allowed | Método HTTP não permitido |
| 409 | Conflict | Exclusão impedida por relacionamento protegido |

Exemplo de FK inexistente ao cadastrar aula (HTTP 400):

```json
{"curso": ["O curso especificado não existe."]}
```

Exemplo de `DELETE /api/cursos/1/` quando o curso possui matrículas (HTTP 409):

```json
{"error": "Não é possível excluir este curso, pois existem matrículas vinculadas a ele."}
```

Exemplo de `DELETE /api/alunos/1/` quando o aluno possui matrículas (HTTP 409):

```json
{"error": "Não é possível excluir este aluno, pois existem matrículas vinculadas a ele."}
```

O `ModeloProtegidoViewSet` captura `ProtectedError` do Django e devolve HTTP 409 com mensagem clara, sem converter a tentativa de exclusão em erro interno 500. O GET de um recurso inexistente retorna 404; o POST para `/api/cursos/resumo/`, que aceita GET, retorna 405.

## 16. Django Admin

Acesse `http://127.0.0.1:8000/admin/` com o superusuário criado localmente. Os quatro models foram registrados no painel administrativo com `list_display`, `list_filter` e `search_fields`, permitindo gerenciar os registros e navegar pelas informações relevantes de cada entidade.

| Entidade | Exemplos de consulta e filtros |
|---|---|
| Curso | Busca por título, instrutor e descrição; filtros por nível, publicação e data |
| Aluno | Busca por nome, e-mail e CPF; filtro por data de cadastro |
| Aula | Busca por título, descrição e curso; filtro por curso |
| Matricula | Busca por aluno e curso; filtros por status, curso e data |

O admin é uma interface distinta da API e algumas validações específicas dos serializers não se aplicam diretamente a ele. Não publique credenciais nem dados pessoais reais em evidências.

## 17. Qualidade e testes

Foram realizados testes manuais no Django Admin e na interface navegável do DRF, verificações no MySQL por meio do DBeaver e testes automatizados usando `APITestCase`.

### Verificações manuais da segunda entrega

| Cenário | Resultado observado |
|---|---|
| API Root com os quatro recursos | HTTP 200 |
| Listagem e consulta de aluno por ID | HTTP 200 |
| Cadastro de aluno | HTTP 201 |
| Atualização parcial de aluno | HTTP 200 |
| Exclusão de aluno sem matrícula | HTTP 204 |
| CPF com quantidade incorreta de dígitos | HTTP 400 |
| CPF e e-mail duplicados | HTTP 400 |
| Filtro de alunos por curso | HTTP 200 |
| Filtro de alunos sem correspondência | HTTP 200, lista vazia |

Na validação da modelagem pelo Django ORM, também foram verificadas as restrições de unicidade de aula e matrícula, a relação N:N, o bloqueio de exclusão por `PROTECT` e a exclusão de aulas por `CASCADE`. Os cenários de integridade da API foram posteriormente cobertos pelos testes automatizados.

### 17.1. Testes da primeira entrega

| Categoria | Quantidade |
|---|---:|
| CRUD | 7 |
| Validações | 7 |
| Filtros | 4 |
| Busca | 3 |
| Ordenação | 2 |
| Publicação | 6 |
| Resumo | 1 |
| **Total** | **30** |

Os 30 testes foram preservados em `cursos/tests.py` e continuam passando após a migração para MySQL e a ampliação da API. O [relatório da primeira entrega](evidencias/testes-automatizados.txt) registra a etapa anterior.

### 17.2. Testes da segunda entrega

O arquivo `cursos/test_api_v2.py` contém três classes de testes e 39 métodos. Os métodos podem conter vários cenários por meio de `subTest`.

| Classe | Quantidade | Cobertura principal |
|---|---:|---|
| SegundaEntregaAPITestCase | 14 | CRUD de aulas e matrículas, filtros, validações, relacionamentos, resumo, 404, 405 e 409 |
| AlunoAPITestCase | 14 | CRUD, campos obrigatórios, duplicidade, formatos, busca e campos somente leitura |
| IntegridadeAPITestCase | 11 | Integridade referencial, limites de nota e progresso, publicação e métodos não permitidos |
| **Total** | **39** | |

Os testes utilizam dados fictícios preparados com `setUpTestData`, verificam respostas HTTP e, em cenários de exclusão e atualização, também consultam o estado dos registros no banco. A suíte verifica `PROTECT`, `CASCADE` e a permanência de aulas e matrículas após tentativas de exclusão protegida.

### 17.3. Execução e resultados

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test cursos -v 2
```

| Suíte | Testes executados | Resultado |
|---|---:|---|
| Entrega 1 | 30 | Aprovados |
| Entrega 2 | 39 | Aprovados |
| **Total** | **69** | **100% aprovados** |

A execução registrada no ambiente MySQL com Docker apresentou `Ran 69 tests in 2.432s` e `OK`, sem falhas ou erros. O tempo depende do ambiente de execução.

![Execução dos 69 testes automatizados](docs/evidencias-v2/testes-69.png)

### 17.4. Validação em clone limpo

O responsável pela qualidade informou no [PR nº 14](https://github.com/Nataliamonteirom/plataforma-cursos-online/pull/14) que realizou a validação em clone limpo, com Docker saudável, migrations aplicadas do zero e 69 testes aprovados. A execução dos 69 testes foi confirmada também pela liderança durante a revisão do PR.

Para reproduzir a validação, clone o repositório em outra pasta e siga as instruções da seção 8. Utilize um banco vazio em ambiente isolado, evitando conflitos com o nome do container e a porta do ambiente existente; não remova os volumes que contêm dados de outro ambiente.

### 17.5. Coleção de requisições

A [coleção do Postman da primeira entrega](postman/Plataforma_de_Cursos_Online.postman_collection.json) contém 26 requisições. Ela é um material da etapa anterior, não atualizado neste README para as novas entidades. Não há registro de execução dessa coleção pelo Postman. Os resultados documentados acima correspondem aos testes do Django REST Framework e às verificações manuais realizadas na interface da API.

## 18. Organização do desenvolvimento

O projeto utiliza Git e GitHub, com branches de trabalho e revisão por Pull Requests.

| Branch | Finalidade |
|---|---|
| `main` | Versão final destinada à entrega |
| `develop` | Integração das funcionalidades |
| `feature/docker-mysql` | Infraestrutura e migração para MySQL |
| `feature/modelagem-v2` | Models, relacionamentos, migrations e admin |
| `feature/api-v2` | API da segunda entrega e correções |
| `feature/testes-v2` | Qualidade e testes automatizados |
| `feature/documentacao-v2` | Branch atribuída à documentação |
| `docs/documentacao-final-v2` | Finalização da documentação pela liderança |

O fluxo consiste em desenvolver em uma branch específica, registrar commits, abrir PR para `develop`, revisar, testar e integrar. A versão final é integrada à `main` após a validação. Os commits utilizam prefixos como `feat`, `fix`, `docs`, `test`, `chore` e `refactor`.

Principais integrações da segunda entrega: [infraestrutura (PR #9)](https://github.com/Nataliamonteirom/plataforma-cursos-online/pull/9), [modelagem (PR #12)](https://github.com/Nataliamonteirom/plataforma-cursos-online/pull/12), [API (PR #13)](https://github.com/Nataliamonteirom/plataforma-cursos-online/pull/13) e [qualidade (PR #14)](https://github.com/Nataliamonteirom/plataforma-cursos-online/pull/14).

## 19. Considerações finais

Na segunda entrega, o projeto evoluiu de uma API de gerenciamento de cursos com SQLite para uma plataforma relacional com MySQL em Docker, quatro entidades integradas e uma suíte de 69 testes automatizados. O desenvolvimento colaborativo, as revisões de código e a validação da integridade dos dados contribuíram para preservar as funcionalidades anteriores e incorporar os novos requisitos.

---

Projeto desenvolvido como atividade final da formação Back-end.

**Grupo 32 — Plataforma de Cursos Online**
