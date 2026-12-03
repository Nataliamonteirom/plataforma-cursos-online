# Plataforma de Cursos Online

## 1. Apresentação

A Plataforma de Cursos Online é um projeto de desenvolvimento de uma API REST que tem como finalidade disponibilizar e gerenciar cursos, permitindo organizar informações como título, descrição, instrutor, carga horária, preço e nível de dificuldade.

O projeto foi desenvolvido utilizando Python, Django e Django REST Framework, aplicando conceitos de desenvolvimento Back-end, modelagem de dados, controle de versão, desenvolvimento colaborativo e qualidade de software.

## 2. Objetivo

O objetivo da plataforma é facilitar o gerenciamento de cursos online, possibilitando o cadastro, a consulta, a atualização, a exclusão e a publicação de cursos.

A aplicação também permite realizar buscas, filtros, ordenações e consultas de informações resumidas sobre os cursos cadastrados, garantindo a organização e a validação dos dados.

## 3. Integrantes e Responsabilidades

O projeto foi desenvolvido por uma equipe composta por cinco integrantes, cada um responsável por uma área específica.

| Integrante | Responsabilidade |
|---|---|
| Natalia | Liderança e Integração |
| Lohana | Modelagem de Dados |
| Fernando | Desenvolvimento da API |
| Joaquim | Qualidade e Testes |
| Tarcio | Documentação do Projeto |

## 4. Tecnologias Utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento do sistema.
- **Django:** framework utilizado para estruturar a aplicação Back-end.
- **Django REST Framework:** framework utilizado para o desenvolvimento da API REST.
- **SQLite:** banco de dados utilizado para armazenar as informações da aplicação.
- **Django ORM:** ferramenta utilizada para realizar operações com o banco de dados.
- **Git:** sistema de controle de versão.
- **GitHub:** plataforma utilizada para armazenamento do código e desenvolvimento colaborativo.

## 5. Funcionalidades

A aplicação disponibiliza as seguintes funcionalidades:

- Cadastro de cursos.
- Listagem de cursos.
- Consulta de cursos por ID.
- Atualização completa de cursos.
- Atualização parcial de cursos.
- Exclusão de cursos.
- Publicação de cursos.
- Filtros por nível e estado de publicação.
- Busca por título, descrição e instrutor.
- Ordenação dos cursos.
- Consulta de informações resumidas.
- Validação dos dados cadastrados.
- Gerenciamento de cursos pelo Django Admin.

## 6. Modelagem dos Cursos

O projeto utiliza o Django ORM para representar os cursos por meio do model `Curso`.

### 6.1. Campos do model

| Campo | Tipo | Descrição |
|---|---|---|
| id | AutoField/BigAutoField | Identificador único gerado automaticamente |
| titulo | CharField | Título do curso, com até 150 caracteres |
| descricao | TextField | Descrição do curso |
| instrutor | CharField | Nome do instrutor, com até 120 caracteres |
| carga_horaria | PositiveIntegerField | Carga horária do curso |
| preco | DecimalField | Preço do curso |
| nivel | CharField | Nível de dificuldade |
| publicado | BooleanField | Indica se o curso está publicado |
| criado_em | DateTimeField | Data e hora de criação do registro |

### 6.2. Níveis dos cursos

O sistema trabalha com três níveis de dificuldade:

| Nível | Valor utilizado na API |
|---|---|
| Iniciante | iniciante |
| Intermediário | intermediario |
| Avançado | avancado |

O nível padrão de um novo curso é Iniciante.

### 6.3. Ordenação padrão

Os cursos são organizados pela data de criação, dos mais recentes para os mais antigos, utilizando o título como critério secundário.

## 7. Estrutura de Pastas do Projeto

A estrutura principal do projeto está organizada da seguinte forma:

```text
plataforma-cursos-online/
│
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── cursos/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── README.md
├── manage.py
└── requirements.txt
```

### Descrição das principais pastas e arquivos

- `config/`: contém as configurações principais do projeto Django.
- `cursos/`: aplicativo responsável pelo gerenciamento dos cursos.
- `migrations/`: armazena as migrações do banco de dados.
- `models.py`: define o modelo de dados.
- `serializers.py`: realiza a serialização e validação dos dados da API.
- `views.py`: contém a lógica das requisições e funcionalidades da API.
- `urls.py`: define as rotas da aplicação.
- `admin.py`: configura o gerenciamento dos cursos pelo Django Admin.
- `tests.py`: arquivo destinado aos testes da aplicação.
- `requirements.txt`: contém as dependências do projeto.
- `manage.py`: permite executar comandos administrativos do Django.
- `.gitignore`: define os arquivos que não devem ser versionados.
- `README.md`: contém a documentação do projeto.

## 8. Instalação e Execução do Projeto

### 8.1. Pré-requisitos

Para executar o projeto, é necessário possuir:

- Python
- Git
- Pip

### 8.2. Clonar o repositório

```bash
git clone https://github.com/Nataliamonteirom/plataforma-cursos-online.git
```

### 8.3. Acessar a pasta do projeto

```bash
cd plataforma-cursos-online
```

Durante o desenvolvimento, utilize a branch develop para acessar a versão integrada do projeto:

```bash
git switch develop
```

### 8.4. Criar o ambiente virtual

```bash
python -m venv venv
```

### 8.5. Ativar o ambiente virtual

No Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
source venv/bin/activate
```

### 8.6. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 8.7. Configurar as variáveis de ambiente

Configure as variáveis de ambiente de acordo com as configurações disponíveis no arquivo `config/settings.py`.

Caso o projeto disponibilize um arquivo `.env.example`, utilize-o como referência para criar o arquivo `.env` local.

Informações sensíveis, como chaves secretas e credenciais, não devem ser enviadas ao repositório.

### 8.8. Aplicar as migrations

```bash
python manage.py migrate
```

### 8.9. Criar um superusuário

Para acessar o painel administrativo do Django, execute:

```bash
python manage.py createsuperuser
```

Informe o nome de usuário, o endereço de e-mail e a senha solicitados.

### 8.10. Iniciar o servidor

```bash
python manage.py runserver
```

Após iniciar o servidor, a aplicação estará disponível nos seguintes endereços:

| Recurso | Endereço |
|---|---|
| API | http://127.0.0.1:8000/api/ |
| Cursos | http://127.0.0.1:8000/api/cursos/ |
| Painel administrativo | http://127.0.0.1:8000/admin/ |

## 9. Documentação da API

A API REST foi desenvolvida utilizando Django REST Framework e permite realizar operações de gerenciamento de cursos.

URL base:

```text
http://127.0.0.1:8000/api/
```

### 9.1. Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | /api/cursos/ | Lista todos os cursos |
| POST | /api/cursos/ | Cadastra um novo curso |
| GET | /api/cursos/{id}/ | Consulta um curso específico |
| PUT | /api/cursos/{id}/ | Atualiza completamente um curso |
| PATCH | /api/cursos/{id}/ | Atualiza parcialmente um curso |
| DELETE | /api/cursos/{id}/ | Exclui um curso |
| POST | /api/cursos/{id}/publicar/ | Publica um curso |
| GET | /api/cursos/resumo/ | Retorna um resumo dos cursos |

### 9.2. Cadastro de curso

Para cadastrar um novo curso, utilize:

```http
POST /api/cursos/
```

Exemplo de requisição:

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

Em caso de sucesso, a API retorna o status HTTP `201 Created`.

Exemplo ilustrativo de resposta:

```json
{
    "id": 1,
    "titulo": "Introdução ao Python",
    "descricao": "Curso de programação para iniciantes.",
    "instrutor": "Maria Silva",
    "carga_horaria": 40,
    "preco": "99.90",
    "nivel": "iniciante",
    "publicado": false,
    "criado_em": "2026-12-03T09:00:00-03:00"
}
```

O identificador e a data de criação são gerados automaticamente.

### 9.3. Consulta de curso por ID

```http
GET /api/cursos/1/
```

Retorna as informações do curso correspondente ao identificador informado.

Caso o curso não exista, a API retorna o status HTTP `404 Not Found`.

### 9.4. Atualização completa

```http
PUT /api/cursos/1/
```

Exemplo:

```json
{
    "titulo": "Python do Básico ao Avançado",
    "descricao": "Curso completo de programação em Python.",
    "instrutor": "Maria Silva",
    "carga_horaria": 80,
    "preco": "149.90",
    "nivel": "avancado"
}
```

### 9.5. Atualização parcial

```http
PATCH /api/cursos/1/
```

Exemplo:

```json
{
    "preco": "79.90"
}
```

O método PATCH permite atualizar somente os campos informados na requisição.

### 9.6. Exclusão de curso

```http
DELETE /api/cursos/1/
```

Em caso de sucesso, a API retorna o status HTTP `204 No Content`.

## 10. Filtros, Busca e Ordenação

### 10.1. Filtro por nível

```http
GET /api/cursos/?nivel=iniciante
```

```http
GET /api/cursos/?nivel=intermediario
```

```http
GET /api/cursos/?nivel=avancado
```

### 10.2. Filtro por publicação

Cursos publicados:

```http
GET /api/cursos/?publicado=true
```

Cursos não publicados:

```http
GET /api/cursos/?publicado=false
```

### 10.3. Combinação de filtros

É possível combinar os filtros disponíveis:

```http
GET /api/cursos/?nivel=iniciante&publicado=true
```

### 10.4. Busca

É possível pesquisar cursos por título, descrição ou instrutor utilizando o parâmetro `search`.

```http
GET /api/cursos/?search=Python
```

```http
GET /api/cursos/?search=Maria
```

### 10.5. Ordenação

A API permite ordenar os cursos pelos seguintes campos:

- titulo
- nivel
- carga_horaria
- criado_em

Ordenação crescente:

```http
GET /api/cursos/?ordering=carga_horaria
```

Ordenação decrescente:

```http
GET /api/cursos/?ordering=-carga_horaria
```

Para realizar uma ordenação decrescente, utilize o sinal de menos antes do nome do campo.

## 11. Publicação de Cursos

Para publicar um curso pela API, deve ser utilizada a rota:

```http
POST /api/cursos/1/publicar/
```

A publicação exige que o curso:

- Possua uma descrição preenchida.
- Possua carga horária maior que zero.

Quando essas condições são atendidas, o campo `publicado` é alterado para `true`.

Caso as condições não sejam atendidas, a API retorna o status HTTP `400 Bad Request`, acompanhado de uma mensagem de erro.

A alteração direta do campo `publicado` não é permitida pelo CRUD da API.

## 12. Resumo dos Cursos

O endpoint de resumo disponibiliza informações gerais sobre os cursos cadastrados.

```http
GET /api/cursos/resumo/
```

As informações retornadas incluem:

- Total de cursos cadastrados.
- Quantidade de cursos publicados.
- Quantidade de cursos não publicados.
- Quantidade de cursos por nível de dificuldade.

## 13. Regras de Negócio e Validações

A aplicação possui regras de validação para garantir a consistência dos dados.

| Regra | Descrição |
|---|---|
| Título | Deve ser informado e respeitar o limite de 150 caracteres |
| Instrutor | Deve ser informado e respeitar o limite de 120 caracteres |
| Carga horária | Deve ser maior ou igual a 1 |
| Preço | Deve ser maior ou igual a zero |
| Cursos gratuitos | São permitidos |
| Nível | Deve corresponder a uma das opções disponíveis |
| Publicação inicial | Cursos cadastrados pela API são inicialmente não publicados |
| Publicação pela API | Deve ocorrer pela ação específica de publicação |
| Descrição | Deve estar preenchida para que um curso seja publicado pela API |
| Curso publicado | Não é permitido remover sua descrição pela API |
| Data de criação | É preenchida automaticamente |

As validações de carga horária e preço foram adicionadas à modelagem utilizando `MinValueValidator`, permitindo que essas regras também sejam verificadas nos formulários do Django Admin.

A API utiliza validações do serializer e do model para rejeitar informações inválidas.

## 14. Códigos de Resposta HTTP

| Código | Status | Descrição |
|---|---|---|
| 200 | OK | Requisição realizada com sucesso |
| 201 | Created | Registro criado com sucesso |
| 204 | No Content | Registro excluído com sucesso |
| 400 | Bad Request | Dados inválidos ou regras de negócio não atendidas |
| 404 | Not Found | Registro não encontrado |
| 405 | Method Not Allowed | Método HTTP não permitido |

## 15. Django Admin

O projeto disponibiliza o painel administrativo do Django para gerenciamento dos cursos.

Endereço:

```text
http://127.0.0.1:8000/admin/
```

O acesso exige um usuário com as permissões necessárias.

O painel administrativo permite:

- Cadastrar cursos.
- Consultar cursos.
- Editar informações.
- Excluir registros.
- Filtrar por nível.
- Filtrar pelo estado de publicação.
- Filtrar pela data de criação.
- Pesquisar por título, instrutor e descrição.

## 16. Qualidade e Testes

Durante o desenvolvimento, foram realizados testes manuais no Django Admin e na interface navegável do Django REST Framework.

Os testes tiveram como objetivo verificar o funcionamento das funcionalidades, a consistência dos dados e a compatibilidade entre a modelagem e a API.

### 16.1. Cenários de testes manuais

| Cenário testado | Resultado observado |
|---|---|
| Listagem de cursos | Sucesso |
| Cadastro de curso válido | HTTP 201 |
| Consulta de curso por ID | HTTP 200 |
| Atualização completa | HTTP 200 |
| Atualização parcial | HTTP 200 |
| Exclusão de curso | HTTP 204 |
| Consulta de curso inexistente | HTTP 404 |
| Carga horária igual a zero | HTTP 400 |
| Carga horária negativa | HTTP 400 |
| Preço negativo | HTTP 400 |
| Cadastro de curso gratuito | HTTP 201 |
| Cadastro de curso pago | HTTP 201 |
| Nível inválido | HTTP 400 |
| Filtros por nível e publicação | Sucesso |
| Busca de cursos | Sucesso |
| Ordenação de cursos | Sucesso |
| Publicação de curso válido | HTTP 200 |
| Publicação sem descrição | HTTP 400 |
| Remoção da descrição de curso publicado | HTTP 400 |
| Endpoint de resumo | HTTP 200 |
| Compatibilidade entre modelagem e API | Sucesso nos cenários verificados |

### 16.2. Verificação das configurações

Para verificar possíveis problemas nas configurações do Django:

```bash
python manage.py check
```

### 16.3. Verificação das migrations

```bash
python manage.py showmigrations cursos
```

### 16.4. Execução dos testes automatizados

O Django disponibiliza o seguinte comando para executar os testes automatizados existentes no projeto:

```bash
python manage.py test
```

Para executar somente os testes do aplicativo cursos:

```bash
python manage.py test cursos
```

Os resultados dos testes automatizados devem ser registrados após sua implementação e execução.

### 16.5. Resultados dos Testes Automatizados

Foram implementados 30 testes automatizados utilizando o Django REST Framework, por meio da classe `APITestCase`.

Todos os testes foram executados com sucesso, sem apresentar erros ou falhas.

| Indicador | Resultado |
|---|---|
| Testes executados | 30 |
| Testes aprovados | 30 |
| Falhas | 0 |
| Erros | 0 |
| Taxa de sucesso | 100% |
| Tempo de execução | 0,153 segundos |

#### Distribuição dos testes

| Categoria | Quantidade | Resultado |
|---|---:|---|
| CRUD | 7 | Aprovado |
| Validações | 7 | Aprovado |
| Filtros | 4 | Aprovado |
| Busca | 3 | Aprovado |
| Ordenação | 2 | Aprovado |
| Publicação de cursos | 6 | Aprovado |
| Resumo dos cursos | 1 | Aprovado |
| **Total** | **30** | **100% de aprovação** |

Os testes verificaram o funcionamento dos endpoints, as regras de negócio, as validações dos dados e a integração entre a modelagem e a API.

Durante a execução, o Django utilizou um banco de dados temporário, preservando os registros existentes no banco de desenvolvimento.

#### Evidências dos testes

O relatório de execução dos testes automatizados está disponível no seguinte arquivo:

- [Evidências dos testes automatizados](evidencias/testes-automatizados.txt)

### 16.6. Coleção de Requisições da API

Foi elaborada uma coleção contendo 26 requisições para facilitar a verificação das funcionalidades da API REST.

A coleção contempla:

- Cadastro, consulta, atualização e exclusão de cursos.
- Validação dos dados.
- Filtros por nível e publicação.
- Busca e ordenação.
- Publicação de cursos.
- Resumo dos cursos.
- Verificação dos códigos de resposta HTTP.

#### Arquivo da coleção

- [Coleção de requisições do Postman](postman/Plataforma_de_Cursos_Online.postman_collection.json)

#### Como utilizar a coleção

1. Inicie o servidor Django com o comando `python manage.py runserver`.
2. Abra o Postman.
3. Clique na opção Import.
4. Selecione o arquivo JSON disponível na pasta `postman`.
5. Execute as requisições na ordem apresentada pela coleção.

A coleção está configurada para utilizar o endereço local `http://127.0.0.1:8000`.

A coleção foi disponibilizada para facilitar a reprodução dos testes da API, mas ainda não foi executada no Postman. A validação automatizada foi realizada com sucesso utilizando o Django REST Framework.

## 17. Organização do Desenvolvimento

O projeto utiliza Git e GitHub para controle de versão e desenvolvimento colaborativo.

### 17.1. Organização das branches

| Branch | Finalidade |
|---|---|
| main | Versão final do projeto |
| develop | Integração das funcionalidades |
| feature/modelagem | Desenvolvimento da modelagem |
| feature/api | Desenvolvimento da API |
| feature/testes | Qualidade e testes |
| docs/documentacao | Documentação do projeto |
| fix/validacoes-curso | Correção das validações da modelagem |

### 17.2. Fluxo de desenvolvimento

O desenvolvimento foi organizado utilizando branches individuais e Pull Requests.

O fluxo consiste em:

1. Desenvolver as atividades na branch correspondente.
2. Realizar commits identificando as alterações.
3. Enviar as alterações ao GitHub.
4. Abrir um Pull Request para a branch develop.
5. Realizar a revisão das alterações.
6. Executar os testes necessários.
7. Aprovar e integrar as funcionalidades.
8. Realizar a integração final na branch main.

### 17.3. Padronização dos commits

O projeto utiliza mensagens de commit que identificam a finalidade das alterações.

| Prefixo | Finalidade |
|---|---|
| feat | Implementação de funcionalidades |
| fix | Correção de problemas |
| docs | Alterações na documentação |
| test | Implementação ou alteração de testes |
| chore | Configurações e manutenção do projeto |
| refactor | Reestruturação de código |

## 18. Considerações Finais

O desenvolvimento da Plataforma de Cursos Online permitiu aplicar conhecimentos relacionados à construção de APIs REST, modelagem de dados, validação de informações, controle de versão e desenvolvimento colaborativo.

A organização das atividades por responsabilidades, a utilização de branches e a revisão por meio de Pull Requests contribuíram para a integração das funcionalidades e a qualidade do projeto.

---

Projeto desenvolvido como atividade final da formação Back-end.

**Grupo 32 — Plataforma de Cursos Online**
