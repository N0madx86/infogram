from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.repository import FeedRepository
from app.schemas.feed import FeedItemResponse


router = APIRouter()


@router.get("/", response_model=list[FeedItemResponse])
def get_feed_items(
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return FeedRepository.get_all(db, limit=limit)
