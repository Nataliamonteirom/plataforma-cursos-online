# Plataforma de Cursos Online

## 1. Apresentação

A Plataforma de Cursos Online é um projeto de desenvolvimento de uma API REST que tem como finalidade disponibilizar e gerenciar cursos, permitindo organizar informações como título, descrição, instrutor, carga horária, preço e nível de dificuldade.

## 2. Objetivo

O objetivo da plataforma é facilitar o gerenciamento de cursos online, possibilitando o cadastro, a consulta e o controle das informações dos cursos, além de contribuir para a organização das matrículas dos alunos.

## 3. Integrantes e Responsabilidades

O projeto foi desenvolvido por uma equipe composta por cinco integrantes, cada um responsável por uma área específica:

## Integrante e Responsabilidade:
* Nathália: Liderança e Integração
* Lohana: Modelagem
* Fernando: Desenvolvimento da API
* Joaquim: Qualidade e Testes
* Tarcio: Documentação do Projeto (README)

## 4. Tecnologias Utilizadas

Para o desenvolvimento da Plataforma de Cursos Online, foram utilizadas as seguintes tecnologias:

* Python: linguagem de programação utilizada no desenvolvimento do sistema.
* Django: framework utilizado para estruturar a aplicação.
* REST Framework: ferramenta utilizada para desenvolver a API REST.
* Git: ferramenta utilizada para controle de versão do código.
* GitHub: plataforma utilizada para armazenar o repositório e colaborar no desenvolvimento do projeto.

## 5. Modelagem dos Cursos

O projeto utiliza o Django ORM para representar os cursos por meio do modelo Curso.

Cada curso possui os seguintes atributos:

## Campo / Tipo / Descrição
titulo / CharField / Título do curso (máximo de 150 caracteres)

descricao	/ TextField	/ Descrição do curso

instrutor / CharField	/ Nome do instrutor

carga_horaria	/ PositiveIntegerField /	Carga horária do curso

preco	/ DecimalField / Preço do curso

nivel / CharField	/ Nível de dificuldade

publicado	/ BooleanField /	Indica se o curso está publicado

criado_em	/ DateTimeField / Data e hora de criação

## Níveis dos cursos

O sistema trabalha com três níveis:

* Iniciante
* Intermediário
* Avançado

O nível padrão de um novo curso é Iniciante.

## Ordenação

Os cursos são organizados pela data de criação, dos mais recentes para os mais antigos, e pelo título como critério secundário.

## 6. Estrutura de Pastas do Projeto

O projeto está organizado da seguinte forma:

plataforma-cursos-online/
│
├── configuração/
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
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── README.md
├── gerenciar.py
└── requisitos.txt

## Descrição das principais pastas e arquivos

* configuração: contém as configurações principais do projeto Django.
* cursos: contém os arquivos responsáveis pelo gerenciamento dos cursos.
* migrations: armazena as migrações do banco de dados.
* models.py: define o modelo de dados dos cursos.
* views.py: responsável pelas visualizações e lógica das requisições.
* urls.py: define as rotas da aplicação.
* requisitos.txt: lista as dependências do projeto.
* gerenciar.py: arquivo utilizado para executar comandos administrativos do Django.

## 7. Instalação e Execução do Projeto

Pré-requisitos

Para executar o projeto, é necessário ter instalado:

* Python
* Git
* Pip (gerenciador de pacotes do Python)

## Passo 1 — Clonar o repositório

git clone https://github.com/Natalianmonteirom/plataforma-cursos-online.git

## Passo 2 — Acessar a pasta do projeto

cd plataforma-cursos-online

## Passo 3 — Instalar as dependências

pip install -r requirements.txt

## Passo 4 — Preparar o banco de dados

python gerenciar.py migrate

## Passo 5 — Executar o servidor

python gerenciar.py runserver

Após iniciar o servidor, o Django disponibilizará a aplicação localmente.

## 8. Documentação da API

A API REST foi desenvolvida utilizando Django REST Framework e permite realizar operações de gerenciamento de cursos.

## 8.1. Endpoints disponíveis

## Método /	Endpoint	/ Descrição
GET	/cursos/	Lista todos os cursos

POST	/cursos/	Cadastra um novo curso

GET	/cursos/{id}/	Consulta um curso específico

PUT	/cursos/{id}/	Atualiza todos os campos editáveis de um curso


PATCH	/cursos/{id}/	Atualiza parcialmente um curso

DELETE	/cursos/{id}/	Exclui um curso
POST	/cursos/{id}/publicar/	Publica um curso

GET	/cursos/resumo/	Retorna um resumo dos cursos cadastrados

## 8.2. Filtros, pesquisas e ordenação

A API permite filtrar, pesquisar e ordenar os cursos.

## Filtros disponíveis:

* nivel: filtra por iniciante, intermediario ou avancado.
* publicado: filtra cursos publicados (true) ou não publicados (false).

## Exemplos:

GET /cursos/?nivel=iniciante
GET /cursos/?publicado=true

## Pesquisa:

É possível pesquisar por título, descrição ou instrutor utilizando o parâmetro search.

GET /cursos/?search=Python

## Ordenação:

É possível ordenar os cursos pelos seguintes campos:

* titulo
* nivel
* carga_horaria
* criado_em

## Exemplo:

GET /cursos/?ordering=titulo

Para ordem decrescente, utilize o sinal de menos antes do campo:

GET /cursos/?ordering=-titulo

## 8.3. Publicação de cursos

Para publicar um curso, deve ser utilizada a rota:

POST /cursos/{id}/publicar/

A publicação exige que o curso possua uma descrição preenchida e carga horária maior que zero.

Caso as condições não sejam atendidas, a API retorna uma mensagem de erro.

## 8.4. Resumo dos cursos

A rota /cursos/resumo/ retorna informações gerais sobre os cursos cadastrados, incluindo:

* Total de cursos.
* Quantidade de cursos publicados.
* Quantidade de cursos não publicados.
* Quantidade de cursos por nível.
