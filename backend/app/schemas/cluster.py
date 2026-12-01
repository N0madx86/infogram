from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ClusterResponse(BaseModel):
    id: int
    summary: str | None = None

    item_count: int
    positive_pct: float
    negative_pct: float
    neutral_pct: float
    sarcasm_pct: float

    dominant_sentiment: str | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
