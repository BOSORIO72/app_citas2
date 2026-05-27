from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import check_connection
from app.routes.perfil_routes import router as perfil_router
from app.routes.match_routes import router as match_router
from app.routes.mensaje_routes import router as mensaje_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Verifica la conexión a MongoDB cuando inicia la API."""
    check_connection()
    yield


app = FastAPI(
    title="💘 App de Citas Románticas – BD III",
    description=(
        "API REST para una aplicación de citas románticas. "
        "Gestiona perfiles de usuarios, matches entre perfiles y mensajes entre ellos. "
        "Construida con FastAPI + MongoDB."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Root"])
def root():
    return {"mensaje": "💘 API de Citas Románticas funcionando correctamente"}


app.include_router(perfil_router)
app.include_router(match_router)
app.include_router(mensaje_router)
