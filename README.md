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
