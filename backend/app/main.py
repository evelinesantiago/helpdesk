from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import APP_NAME
from app.core.database import Base, engine
from app.tickets.router import router as tickets_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Por enquanto as tabelas são criadas na inicialização.
    # Na próxima etapa isso será substituído por migrations com Alembic.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title=APP_NAME, version="0.1.0", lifespan=lifespan)
app.include_router(tickets_router)


@app.get("/health", tags=["infra"])
def health():
    return {"status": "ok"}
