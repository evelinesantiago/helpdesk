# 🎫 Helpdesk

[![CI](https://github.com/evelinesantiago/helpdesk/actions/workflows/ci.yml/badge.svg)](https://github.com/evelinesantiago/helpdesk/actions/workflows/ci.yml)

Sistema de chamados internos (help desk): usuários abrem tickets e a equipe de suporte acompanha o atendimento.
Projeto de portfólio com foco em boas práticas de Engenharia de Software.

> 🚧 Em desenvolvimento. Veja o [roadmap](#-roadmap).

## 🛠️ Stack

| Camada | Tecnologia |
|---|---|
| API | Python 3.12 + FastAPI |
| Banco de dados | PostgreSQL 16 + SQLAlchemy 2 |
| Infra | Docker + Docker Compose |
| CI | GitHub Actions (ruff + pytest + build Docker) |

## 🏗️ Arquitetura

O código é organizado **por domínio**, não por tipo de arquivo (inspirado em DDD):

```
backend/app/
├── core/        # configuração e conexão com o banco
└── tickets/     # domínio de tickets
    ├── models.py    # entidade e enums (status, prioridade)
    ├── schemas.py   # contratos de entrada/saída da API
    ├── service.py   # regras de negócio
    └── router.py    # rotas HTTP
```

As rotas só lidam com HTTP; as regras ficam no `service`, o que facilita testar e evoluir.

## 🚀 Como rodar

Pré-requisito: [Docker](https://www.docker.com/).

```bash
docker compose up --build
```

- API: http://localhost:8000
- Documentação interativa (Swagger): http://localhost:8000/docs

### Rodar os testes

```bash
cd backend
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
```

## 📡 Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | Verifica se a API está no ar |
| POST | `/tickets` | Abre um ticket |
| GET | `/tickets?status=open` | Lista tickets (filtro opcional por status) |
| GET | `/tickets/{id}` | Detalha um ticket |
| PATCH | `/tickets/{id}` | Atualiza status, prioridade ou texto |
| DELETE | `/tickets/{id}` | Remove um ticket |

## 🗺️ Roadmap

- [x] CRUD de tickets com FastAPI + PostgreSQL
- [x] Docker Compose e pipeline de CI
- [ ] Migrations com Alembic
- [ ] Autenticação (JWT) e perfis: solicitante e atendente
- [ ] Front-end em React + TypeScript
- [ ] IA: classificação automática de prioridade e sugestão de resposta
- [ ] Deploy no Google Cloud Run

## 🧠 Decisões técnicas

- **FastAPI**: validação automática com Pydantic e documentação Swagger gerada sem esforço.
- **Testes com SQLite em memória**: rodam em segundos, sem depender do Postgres; a camada de serviço é a mesma.
- **Organização por domínio**: cada domínio novo (usuários, atendimento) vira uma pasta independente.
