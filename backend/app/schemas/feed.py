from datetime import datetime

from pydantic import BaseModel, ConfigDict


class FeedItemBase(BaseModel):
    source_name: str
    source_type: str
    title: str
    url: str
    content: str | None = None
    content_type: str | None = None
    published_at: datetime | None = None


class FeedItemCreate(FeedItemBase):
    pass


class FeedItemResponse(FeedItemBase):
    id: int
    collected_at: datetime
    sentiment: str | None = None
    sarcasm: bool | None = None
    cluster_id: int | None = None

    model_config = ConfigDict(from_attributes=True)
