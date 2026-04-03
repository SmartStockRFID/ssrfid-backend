🌎 [English](README.md) | 🇧🇷 [Português](README.pt-br.md)

# API de Controle de Inventário - (Projeto Smart Stock)


![Python](https://img.shields.io/badge/python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

API REST para gerenciamento de inventário com RFID, desenvolvida como parte do **Programa EmbarcaTech**. Permite sessões de verificação de estoque em tempo real, gerenciamento do catálogo de produtos e geração de relatórios por meio de uma API estruturada com controle de acesso por perfil.

Construída com **FastAPI**, **SQLAlchemy** e **PostgreSQL**.

## Funcionalidades

- **Autenticação JWT** com rotação de tokens
- **Controle de acesso por perfil** — roles `admin` e `stockist`
- **Gerenciamento de Peças** — CRUD completo com listagem filtrável
- **Sessões de conferência de estoque** — iniciar, registrar leituras RFID, registrar eventos, encerrar ou cancelar
- **Relatórios** — métricas de inventário e geração de PDF
- **Migrações de banco de dados** via Alembic
- **Suite de testes de integração** com pytest e banco SQLite em memória

## 🛠️ Tecnologias

| Camada       | Tecnologia                      |
|:-------------|:--------------------------------|
| Framework    | FastAPI 0.116                   |
| ORM          | SQLAlchemy 2.0 + psycopg3       |
| Banco        | PostgreSQL 16                   |
| Migrações    | Alembic                         |
| Linting      | Ruff                            |
| Testes       | pytest + pytest-asyncio         |
| Runtime      | Python 3.13                     |


## 💻 Instalação e Uso

### Pré-requisitos
- [Docker](https://docs.docker.com/engine/install/)


### 1. Clone o repositório
```bash
git clone {repositório do smartstock-backend}
cd smartstock-backend
```


### 2. Configure as variáveis de ambiente
```bash
cp .env.example .env
```

Edite o `.env` com as configurações necessárias.

### 3. Inicie o projeto
```bash
# Subir os serviços
docker compose -f local.yml up

# Subir e forçar reconstrução das imagens
docker compose -f local.yml up --build
```

Para parar e remover os containers:

```bash
docker compose -f local.yml down
```

A API estará disponível em [`http://localhost:8000`](http://localhost:8000). A documentação interativa fica em [`http://localhost:8000/docs`](http://localhost:8000/docs).

### 4. Crie o usuário admin:
```sh
docker compose -f local.yml run --rm fastapi task cli createsuperuser
```

### 5. (Opcional) Popule o banco de produtos com dados de exemplo:

```bash
docker compose -f local.yml run --rm fastapi task cli seed
```


## 📖 Documentação da API

A API é dividida nos seguintes grupos de recursos:

- **`/auth`** — Login, refresh de token e dados do usuário autenticado
- **`/pecas`** — CRUD de peças (mutações restritas a `admin`)
- **`/conferencia`** — Sessões de conferência de estoque com leituras RFID e eventos
- **`/relatorios`** — Métricas de inventário e exportação em PDF
- **`/usuarios`** — Gerenciamento de usuários (restrito a `admin`)

Todos os endpoints requerem token `Bearer`, salvo indicação contrária. A documentação interativa completa com exemplos de request/response está disponível em `/docs`.

## Testes

Os testes de integração rodam com banco SQLite em memória — sem dependências externas.

```bash
# Executar todos os testes
task test

# Executar com relatório de cobertura
task test-cov
```

Após `task test-cov`, abra `htmlcov/index.html` para visualizar o relatório de cobertura.

## Comandos Disponíveis

| Task               | Comando               | Descrição                                        |
|:-------------------|:----------------------|:-------------------------------------------------|
| `up`               | `task up`             | Inicia o servidor de desenvolvimento com reload  |
| `migrate`          | `task migrate`        | Aplica as migrações de banco                     |
| `makemigrations`   | `task makemigrations "msg"` | Gera uma nova migração                     |
| `createsuperuser`  | `task createsuperuser`| Cria um usuário admin interativamente            |
| `cli seed`         | `task cli seed`       | Popula o banco com produtos de exemplo           |
| `test`             | `task test`           | Executa a suite de testes                        |
| `test-cov`         | `task test-cov`       | Executa testes com relatório de cobertura HTML   |
| `requirements`     | `task requirements`   | Regenera `requirements.txt` via `uv`             |
---

## 🏗️ Estrutura do Projeto

```
app/
├── main.py              # App FastAPI e configuração de middlewares
├── auth.py              # Criação e verificação de tokens JWT
├── database.py          # Gerenciamento de sessões SQLAlchemy
├── settings.py          # Configuração baseada em variáveis de ambiente
├── seed.py              # Populamento de dados de exemplo
├── cli/                 # CLI com Typer (createsuperuser, seed)
├── core/                # Tratadores de exceção e utilitários compartilhados
├── models/              # Modelos ORM SQLAlchemy
├── schemas/             # Schemas Pydantic de request/response
├── crud/                # Funções de consulta ao banco de dados
└── routers/             # Handlers de rotas FastAPI

tests/                   # Testes de integração (pytest + SQLite em memória)
tk_client/               # Cliente desktop Tkinter opcional para testes locais
migrations/              # Histórico de migrações Alembic
```
## Cliente Desktop (Opcional)

O diretório `tk_client/` contém uma interface Tkinter para testes locais da API, sem necessidade de ferramentas como curl ou Postman. Para usá-la, configure um ambiente Python local e execute:

```bash
python tk_client/main.py
```

> **Pré-requisito:** Python 3.13 instalado localmente com as dependências do `tk_client/`.

## 📄 Licença

Este projeto está licenciado sob a Licença MIT.
Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autores

Este projeto foi criado e mantido por:

- **[Francisco Felipe](https://github.com/felipecastro-n)**
- **[Ryan Faustino Carvalho](https://github.com/Jpedro23)**
---


Desenvolvido para o projeto **Smart Stock** dentro do **Programa EmbarcaTech**.
