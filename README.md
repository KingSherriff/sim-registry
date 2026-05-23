# sim-registry

A REST API for tracking AI simulations, agents, and results. Built with Django, Django REST Framework, and PostgreSQL, fully containerised with Docker Compose.

## Stack

- **Backend:** Python 3.13, Django 6, Django REST Framework
- **Database:** PostgreSQL 16
- **Infrastructure:** Docker, Docker Compose

## Models

- **Simulation** — tracks a named simulation and its status
- **Agent** — belongs to a simulation, represents a running agent
- **Result** — belongs to a simulation, stores output and score

## Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET/POST | `/api/simulations/` | List or create simulations |
| GET/PUT/DELETE | `/api/simulations/{id}/` | Retrieve, update, or delete a simulation |
| GET/POST | `/api/agent/` | List or create agents |
| GET/PUT/DELETE | `/api/agent/{id}/` | Retrieve, update, or delete an agent |
| GET/POST | `/api/results/` | List or create results |
| GET/PUT/DELETE | `/api/results/{id}/` | Retrieve, update, or delete a result |

## Getting started

**Requirements:** Docker Desktop

1. Clone the repo
2. Copy the example env file and fill in your values:
   ```
   cp .env.example .env
   ```
3. Start everything:
   ```
   docker compose up --build
   ```
4. Run migrations:
   ```
   docker compose exec web python sim_registry_django/manage.py migrate
   ```
5. Visit `http://localhost:8000/api/`

## Environment variables

Create a `.env` file in the project root:

```
SECRET_KEY=your-django-secret-key
POSTGRES_DB=your-db-name
POSTGRES_USER=your-db-user
POSTGRES_PASSWORD=your-db-password
POSTGRES_HOST=db
POSTGRES_PORT=5432
```