from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.repository import ClusterRepository
from app.schemas.cluster import ClusterResponse


router = APIRouter()


@router.get("/", response_model=list[ClusterResponse])
def get_clusters(
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return ClusterRepository.get_all(db, limit=limit)
