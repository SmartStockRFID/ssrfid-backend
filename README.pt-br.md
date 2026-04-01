🌎 [English](README.md) | 🇧🇷 [Português](README.pt-br.md)

# API de Controle de Inventário - (Projeto Smart Stock)

API para gerenciamento de inventário com suporte a produtos e etiquetas RFID.

Desenvolvida com FastAPI, SQLAlchemy e PostgreSQL, incluindo autenticação via JWT e scripts para administração e migração de banco de dados.

## Principais Funcionalidades
- **Autenticação JWT** (usuário e administrador)
- **CRUD de produtos e inventários**
- **Scripts** de migração de banco
- **Interface Tkinter** para testes locais

## Estrutura de Pastas
```
app/
  ├── main.py            # Inicialização FastAPI
  ├── database.py        # Conexão e sessão com o banco
  ├── settings.py        # Configurações (POSTGRES_URL)
  ├── models/            # Modelos SQLAlchemy (produto, usuario)
  ├── schemas/           # Schemas Pydantic
  ├── crud/              # Funções CRUD
  ├── routers/           # Rotas FastAPI
  ├── auth.py            # Autenticação JWT
  ├── seed.py            # Popula peças, etiquetas e cria admin
  └── cli/               # Script para criação de usuário admin e execução do `seed`

tk_client/            
  └── main.py            # Interface Tkinter
```

## Configuração
1. Crie um arquivo .env com base no .env.example e adicione as configurações necessárias:
   ```bash
   cp .env.example .env
   ```

2. **Instale as dependências:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Crie o usuário admin:**
   ```sh
   task cli createsuperuser
   ```

4. **(Opcional) Popule o banco de dados de produtos com dados mock**
   ```sh
   task cli seed
   ```

5. **Inicie o servidor:**
   ```sh
   uvicorn app.main:app --reload
   ```

6. **(Opcional) Rode a interface Tkinter:**
   ```sh
   python tk_client/main.py
   ```

## Endpoints Principais
- `POST /login` — Autenticação JWT
- `GET | GET/{id} /pecas` — Listar produtos
- `POST | PATCH{id} | DELETE{id} /pecas` — Mutações de produtos
- `POST /usuarios` — Criar usuário (acessível somente para admin)

---

Desenvolvido para o projeto **Smart Stock** dentro do **Programa EmbarcaTech**.
