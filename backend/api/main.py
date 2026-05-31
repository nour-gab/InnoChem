from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import pipeline, hitl, feedback, export_route

def create_app() -> FastAPI:
    app = FastAPI(title="InNOChem API", version="1.0.0", docs_url="/docs")
    app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])
    app.include_router(pipeline.router, prefix="/pipeline")
    app.include_router(hitl.router, prefix="/hitl")
    app.include_router(feedback.router, prefix="/feedback")
    app.include_router(export_route.router, prefix="/export")
    return app

app = create_app()
