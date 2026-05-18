from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.web.backend.lifespan import load_ontology_graph_lifespan
from app.web.backend.chat import router as chat_router

BASE_DIR = Path(__file__).resolve().parent  # папка, где лежит main.py
FRONTEND_STATIC_DIR = BASE_DIR / "app" / "web" / "frontend" / "static"

app = FastAPI(title="MAGA", lifespan=load_ontology_graph_lifespan)
app.include_router(chat_router)

app.mount("/static", StaticFiles(directory=str(FRONTEND_STATIC_DIR)), name="static")

print("RUNNING FILE:", __file__)


@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse(str(FRONTEND_STATIC_DIR / "main.html"))
