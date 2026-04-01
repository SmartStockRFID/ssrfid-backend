🌎 [English](README.md) | 🇧🇷 [Português](README.pt-br.md)

# Inventory Control API - (Smart Stock Project)

API for inventory management with support for products and RFID tags.

Developed with FastAPI, SQLAlchemy, and PostgreSQL, including JWT authentication and scripts for database administration and migration.

## Key Features
- **JWT Authentication** (user and admin)
- **CRUD for products and inventory**
- **Database migration scripts**
- **Tkinter Interface** for local testing

## Folder Structure

```
app/
├── main.py            # FastAPI initialization
├── database.py        # Database connection and session
├── settings.py        # Configurations (POSTGRES_URL)
├── models/            # SQLAlchemy models (product, user)
├── schemas/           # Pydantic schemas
├── crud/              # CRUD functions
├── routers/           # FastAPI routes
├── auth.py            # JWT Authentication
├── seed.py            # Seed products, tags, and create admin
└── cli/               # Script to create admin user and run `seed`

tk_client/
└── main.py            # Tkinter interface
```


## Setup
1. Create a `.env` file based on `.env.example` and add the necessary configurations:
   ```bash
   cp .env.example .env
   ```

2. **Install dependencies:**

   ```sh
   pip install -r requirements.txt
   ```

3. **Create the admin user**

   ```sh
   task cli createsuperuser
   ```

4. **(Optional) Populate the product database with mock data:**

   ```sh
   task cli seed
   ```

5. **Start the server:**

   ```sh
   uvicorn app.main:app --reload
   ```

6. **(Optional) Run the Tkinter interface:**

   ```sh
   python tk_client/main.py
   ```

## Main Endpoints

* `POST /login` — JWT Authentication
* `GET | GET/{id} /pecas` — List products
* `POST | PATCH{id} | DELETE{id} /pecas` — Product mutations
* `POST /usuarios` — Create user (only accessible to admin)

---

Developed for the **Smart Stock** project within the **EmbarcaTech Program**.
