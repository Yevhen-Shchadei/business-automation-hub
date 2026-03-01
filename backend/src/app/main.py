from fastapi import FastAPI

from app.api.routes_health import router as health_router
from app.api.routes_workflows import router as workflows_router

app = FastAPI(title="Business Automation Hub", version="0.1.0")

app.include_router(health_router)
app.include_router(workflows_router)
