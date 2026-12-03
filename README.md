# ACH FinTech Dashboard

A full-stack payment-processing dashboard for the Automated Clearing House (ACH)
network, built container-first with Docker.

**Stack:** Python · FastAPI · PostgreSQL · Nginx · Docker Compose

## Architecture

Four cooperating containers:

| Service       | Tech              | Purpose                            |
|---------------|-------------------|------------------------------------|
| `web`         | Nginx             | Static UI (d3.js visualization)    |
| `api`         | FastAPI (Uvicorn) | REST endpoints over the DB         |
| `postgres`    | PostgreSQL 16     | Data persistence via named volume  |
| `cloudbeaver` | CloudBeaver       | Web-based DB administration        |

Data flows browser → Nginx → FastAPI → PostgreSQL, orchestrated by
Docker Compose's internal network (services address each other by name).

## Running

Requires Docker.

1. Provide database credentials (never committed):

   cp db/.env.example db/.env

   …then edit the values.

2. Build and start:

   docker compose up -d --build

3. Visit:

   - UI: http://localhost:3000
   - API: http://localhost:8000
   - DB console: http://localhost:8080

## Engineering notes

- Secrets externalized via `env_file`; verified excluded from VCS
- Layer-ordered Dockerfiles for cache-efficient builds
- Container health checks (`pg_isready`) for honest readiness signaling
- CORS restricted to exact origin and GET-only (principle of least privilege)

## Credits & attribution

Built while working through *Build Financial Software with Generative AI (From
Scratch)* by Christopher Kardell and Mark Brouwer (Manning) — a hands-on guide
to modernizing an ACH payment system across agile sprints.

Where the book's authors reached for ChatGPT and GitHub Copilot, this project
was built with [Lumo](https://lumo.proton.me), Proton's AI assistant — pair-
programmed step by step, with plenty of "trust but verify" along the way.
Thanks to Proton for building an AI collaborator that respects both privacy
and pedagogy.