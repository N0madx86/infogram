from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.database.database import create_tables

from app.api.routes import feed, clusters

from app.api.routes import pipeline


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan
)

app.include_router(
    feed.router,
    prefix="/api/feed",
    tags=["Feed"]
)

app.include_router(
    clusters.router,
    prefix="/api/clusters",
    tags=["Clusters"]
)

app.include_router(
    pipeline.router,
    prefix="/api/pipeline",
    tags=["Pipeline"]
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }


